# Web 实现

## 从语义控件开始

沿用现有组件和样式系统。导航用链接，执行操作用按钮，互斥选择用与行为匹配的控件。可点击内容保留在 DOM 中，独立绘制玻璃装饰。装饰层不接收指针、不进入读屏顺序，不把焦点轮廓裁进圆角。

下面是一个可单独验证的**透明近似**。底图取自页面，默认实色，只有验证背景可读后才加 `data-surface="clear"`。示例假设浅色背景，深色或不可预测背景需重新选配前景与表面。收藏状态只演示本地切换，接入项目时改用已有状态与命令。

**先沿轮廓画高光，再裁出受光段。** 无边框的玻璃层与伪元素共用尺寸、圆角和变换。左上角的反光用无模糊内阴影绘制，`clip-path` 只决定显示哪一段。调整光位时移动裁切范围，保持 `inset: 0`。不要用独立的扁椭圆模拟弧线。若宿主已有边框，绝对定位的起点在边框内侧，可把底色与高光交给同一个无边框装饰层绘制。

```html
<button class="glass-save" type="button" data-surface="clear" aria-pressed="false">
  <span aria-hidden="true">♡</span> 收藏
</button>
<style>
  .glass-save {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: .5rem;
    min-inline-size: 44px;
    min-block-size: 44px;
    padding: .5rem 1rem;
    font: inherit;
    color: #10283a;
    background: #f2f7fa;
    border: 0;
    border-radius: 9999px;
    box-shadow: 0 3px 7px rgb(11 35 47 / 16%);
  }
  .glass-save[data-surface="clear"] { background: rgb(235 247 255 / 14%); }
  .glass-save[data-surface="clear"]::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    box-shadow: inset 1px 1px 0 rgb(255 255 255 / 65%);
    clip-path: inset(0 62% 54% 0);
    pointer-events: none;
  }
  .glass-save:active { box-shadow: inset 0 1px 3px rgb(11 35 47 / 25%); }
  .glass-save:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }
  @media (prefers-reduced-transparency: reduce), (forced-colors: active) {
    .glass-save[data-surface] { background: #f2f7fa; box-shadow: none; }
    .glass-save[data-surface]::before { display: none; }
  }
  @media (forced-colors: active) {
    .glass-save[data-surface] { background: ButtonFace; color: ButtonText; border: 1px solid ButtonText; }
    .glass-save:focus-visible { outline-color: Highlight; }
  }
</style>
<script>
  const save = document.querySelector(".glass-save");
  save.addEventListener("click", () => {
    const next = save.getAttribute("aria-pressed") !== "true";
    save.setAttribute("aria-pressed", String(next));
    save.querySelector("span").textContent = next ? "♥" : "♡";
  });
</script>
```

## 需要真实边缘折射时

处理多个控件之间的液桥时，使用[共享 SVG 滤镜](fusion.md)。[单文件示例](../assets/fusion-demo.html)演示两种形状、水滴平移、可调阻尼与一张连续位移图。语义状态使用 `aria-selected`，视觉权重用同一帧的水滴位置更新 CSS 变量，选中标记始终保留在原节点上。移植时换成项目的背景纹理与实际控件尺寸，多个实例应使用互不冲突的滤镜 ID。

- 页面已经有可采样的场景纹理、同源图片或自行绘制的画布时，采用[边缘重采样](glass-material.md)。装饰画布只占控件的可见区域，跟随容器尺寸、图片裁切位置、滚动和像素比更新。不要把整页 DOM 当作可直接读取的位图。
- 读取跨域图片像素前核实[资源访问条件](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/CORS_enabled_image)。来源不允许读取、图像未加载或绘图上下文丢失时，回到基础控件。不得靠关闭浏览器限制实现效果。
- 指针跟随只在可悬停且允许动效时开启。用一次 `requestAnimationFrame` 合并更新，离开、切后台或卸载时取消待处理帧与监听。用 `prefers-reduced-motion` 停用跟随和弹性变形。
- [减少透明度查询](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency)支持范围有限。不能依靠它挽救默认低对比度。项目有实色偏好时同步关掉采样与反光。[强制颜色模式](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)下保留系统配色与可见边框。

## 布局检查

以组件容器的实际宽度决定何时折叠，尤其注意分栏和嵌入视图。固定浮栏用实测高度加安全间距设置内容留白和滚动容器的 `scroll-padding`。只裁切装饰层，菜单避开祖先裁切与层叠上下文。用键盘滚到首尾，在窄屏、触控和页面缩放后各验证一次。
