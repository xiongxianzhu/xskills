// Pale maple, tangential cut. Input is in 4K tabletop pixels, output is sRGB albedo.
float wmHash(ivec2 ij) {
    uvec2 k = uvec2(ij);
    uint h = k.x * 0x86d516e5u + k.y * 0xc2b2ae35u + 0x9e3779b9u;
    h = (h ^ (h >> 16u)) * 0x7feb352du;
    h = (h ^ (h >> 15u)) * 0x846ca68bu;
    return float(h ^ (h >> 16u)) * (2.0 / 4294967296.0) - 1.0;
}

float wmN(vec2 p) {
    ivec2 i = ivec2(floor(p));
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(mix(wmHash(i), wmHash(i + ivec2(1, 0)), f.x),
               mix(wmHash(i + ivec2(0, 1)), wmHash(i + ivec2(1, 1)), f.x), f.y);
}

float wmBand(float t, float width) {
    float d = t / width;
    return exp(-d*d);
}

// A section through the summer and winter growth of individual years.
float wmGrowth(float phase, float ripple, float grain) {
    float v = 0.;
    for(int n=-1; n<=1; ++n){
        int y = int(floor(phase+.5))+n;
        float crop = wmHash(ivec2(y, 71));
        float wet = wmHash(ivec2(y, 23));
        float density = .74 + .44*wet + .14*crop;
        float d = phase - float(y) + .19*wmHash(ivec2(y, 49));
        float thick = 1.+.18*crop+.22*ripple;
        float mature = wmBand(d+.059,.113*thick);
        float boundary = wmBand(d,.039*thick);
        float early = wmBand(d-.103,.081*thick);
        float fine = wmBand(d+.204+.044*crop,.049);
        v+=density*(mature*.46+boundary*(.73+.18*grain) - early*.47
                 + fine*.19*smoothstep(-.3,.8,crop+ripple));
    }
    return v;
}

vec3 maple(vec2 p) {
    vec2 q=p+vec2(439.,729.);
    float warp=33.*wmN(q/vec2(945.,517.))+10.*wmN(q/vec2(426.,251.))
               +2.3*wmN(q/vec2(161.,69.))+.65*wmN(q/vec2(68.,31.));
    float y=p.y+.016*(p.x-1920.)+warp;
    vec2 uv=vec2(q.x,y);
    float cloud=wmN(uv/vec2(529.,103.));
    float ripple=wmN(uv/vec2(317.,35.5));
    float fine=wmN(uv/vec2(123.,8.7));
    float line=wmN(uv/vec2(93.,3.6));
    float grain=wmN(uv/vec2(52.,1.8));
    float tick=wmN(uv/vec2(13.9,1.23));
    float tooth=wmHash(ivec2(floor(p)));

    // A shallow taper and drift of the pith give the crown its asymmetry.
    float pitch=503.+.036*p.x+27.*wmN(q/vec2(1150.,703.));
    float z=y-894.-.009*p.x-.000006*p.x*p.x;
    float radius=length(vec2(z,pitch));
    radius+=11.9*wmN(vec2(radius/93.,q.x/1537.))
           +3.9*wmN(vec2(radius/38.,q.x/814.))
           +1.8*cloud+.90*ripple+.42*fine+.23*line+.21*grain+.14*tick;
    float phase=radius/31.8;
    float rings=wmGrowth(phase,ripple,line)-.079;
    rings*=1.02+.35*wmN(uv/vec2(518.,91.))+.21*ripple;

    // Fine diffuse pores, short radial ray flecks and longitudinal fibres.
    float pore=smoothstep(.47,.88,.74*tick+.38*grain+.13*tooth+.12*fine);
    float ray=smoothstep(.59,.88,wmN(uv/vec2(24.,3.1))+.13*line);
    float amt=4.1*cloud+3.3*ripple+3.1*fine+3.3*line+3.5*grain+3.4*tick
            -12.8*rings-(16.+11.*rings)*pore+5.8*ray;
    float tint=4.4*wmN(q/vec2(832.,457.))+2.1*wmN(q/vec2(244.,111.));
    vec3 wood=vec3(232.,213.,190.)+vec3(.81,.99,1.12)*amt
             +vec3(.46,.92,1.39)*tint+vec3(1.96*tooth);
    return clamp(wood/255.,0.,1.);
}
