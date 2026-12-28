"""Prism Jelly | deterministic 4K offscreen renderer. A single image is the only input."""

import sys
from pathlib import Path

import moderngl as gl
import numpy as np
from motion import grid, motion
from PIL import Image, ImageOps

ASSETS = Path(__file__).resolve().parents[1] / "assets"
TOFU = (1.0, 249 / 255.0, 235 / 255.0)
VERT = """#version 330
void main() {
    vec2 a = vec2((gl_VertexID<<1)&2, gl_VertexID&2);
    gl_Position = vec4(a*2.-1., 0., 1.);
}
"""


def code(name):
    return (ASSETS / "shaders" / (name + ".glsl")).read_text(encoding="utf8")


def fit_bounds(size):
    """The long edge occupies 1824 pixels, with even dimensions for H.264."""
    k = 912.0 / max(size)
    return tuple(max(1, round(i * k)) for i in size)


def context():
    # EGL can provide headless GL on Linux without a running X server.
    reasons = []
    for opts in [{"backend": "egl"}, {}] if sys.platform.startswith("linux") else [{}]:
        try:
            return gl.create_standalone_context(require=330, **opts)
        except Exception as exc:  # noqa: BLE001 - glcontext backends may raise plain Exception.
            reasons.append(str(exc))
    raise RuntimeError("需要 OpenGL 3.3 离屏上下文。" + " / ".join(reasons))


def read_photo(path):
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im)
        if "A" in im.getbands() or "transparency" in im.info:
            canvas = Image.new("RGB", im.size, "white")
            rgba = im.convert("RGBA")
            canvas.paste(rgba, mask=rgba.getchannel("A"))
            return canvas
        return im.convert("RGB")


def swatches(photo, grids):
    atlas = np.zeros((15, 128, 128, 3), dtype=np.uint8)
    for s in range(3, 15):
        cols, rows = grids[s]
        atlas[s, :rows, :cols] = np.asarray(photo.resize((cols, rows), Image.Resampling.BOX))
    return atlas


class Renderer:
    def __init__(self, source, width=3840):
        self.size = width, width * 9 // 16
        if width % 16:
            raise ValueError("Width must be a multiple of 16.")
        self.source = Path(source)
        photo = read_photo(self.source)
        self.rgb = TOFU
        self.swatch = "#" + "".join(f"{round(255 * c):02X}" for c in self.rgb)
        self.bounds = fit_bounds(photo.size)
        self.proof = photo.resize(tuple(2 * i for i in self.bounds), Image.Resampling.LANCZOS)
        self.ctx = ctx = context()
        print(ctx.info["GL_RENDERER"], photo.size, self.swatch, self.proof.size, flush=True)
        wood = ctx.program(
            vertex_shader=VERT,
            fragment_shader="#version 330\n"
            + code("wood")
            + """
        out vec4 color;
        void main(){
            vec2 p = gl_FragCoord.xy;
            vec2 q = (p-vec2(1920.,1080.))/1920.;
            float brightness = 1.041-.078*dot(q,q)-.042*q.x-.050*q.y;
            brightness += .019*cos(4.1*q.x-1.85*q.y+.9);
            color = vec4(maple(p)*brightness,1.);
        }""",
        )
        self.board = ctx.texture((3840, 2160), 4)
        tf = ctx.framebuffer([self.board])
        tf.use()
        ctx.vertex_array(wood, []).render(vertices=3)
        self.board.build_mipmaps()
        self.reference = ctx.texture(self.proof.size, 3, self.proof.tobytes(), alignment=1)
        self.reference.build_mipmaps()
        for unit, tex in enumerate([self.board, self.reference]):
            tex.filter = gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR
            tex.repeat_x = tex.repeat_y = False
            tex.use(unit)
        self.grids = [grid(s, self.bounds) for s in range(15)]
        self.pigments = ctx.texture_array(
            (128, 128, 15), 3, swatches(photo, self.grids).tobytes(), alignment=1
        )
        self.pigments.filter = gl.NEAREST, gl.NEAREST
        self.pigments.use(2)
        shader = "\n".join(map(code, ["common", "knife", "jelly", "scene"]))
        self.program = ctx.program(vertex_shader=VERT, fragment_shader=shader)
        self.vao = ctx.vertex_array(self.program, [])
        self.fbo = ctx.framebuffer([ctx.texture(self.size, 4)])
        self.fbo.use()
        self.bind(
            {
                "board": 0,
                "reference": 1,
                "pigments": 2,
                "pixel": 3840.0 / width,
                "jellyColor": self.rgb,
                "bounds": self.bounds,
                "gridSizes": self.grids,
            }
        )

    def bind(self, settings):
        for key, value in settings.items():
            if key in self.program:
                self.program[key].value = value

    def draw(self, sec):
        self.bind(motion(sec, self.bounds))
        self.vao.render(vertices=3)
        return self.fbo.read(components=3, alignment=1)

    def still(self, sec):
        return Image.frombytes("RGB", self.size, self.draw(sec))
