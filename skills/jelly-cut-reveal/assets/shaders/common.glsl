#version 330
uniform sampler2D board,reference;
uniform float pixel,lift,glint,beat,spacing;
uniform vec2 tangent,normal,origin;
uniform vec2 bounds;
uniform vec3 jellyColor;
uniform sampler2DArray pigments;
uniform int stage,playing,drops;
out vec4 color;
const vec2 canvas=vec2(3840,2160);
float sat(float v) {return clamp(v,0.,1.);}
float sq(float x){return x*x;}
float bell(float u){return exp(-u*u);}
float band(float x,float a,float b,float s){
    return smoothstep(a-s,a+s,x)*(1.-smoothstep(b-s,b+s,x));
}
float hash21(vec2 p){
    vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    q+=dot(q,q.yzx+33.33);
    return fract((q.x+q.y)*q.z);
}
float n2(vec2 p){
    vec2 j=floor(p),f=fract(p); f=f*f*(3.-2.*f);
    return mix(mix(hash21(j),hash21(j+vec2(1,0)),f.x),
               mix(hash21(j+vec2(0,1)),hash21(j+1.),f.x),f.y);
}
float boxDist(vec2 q,vec2 halfSize,float r){
    vec2 d=abs(q)-halfSize+r;
    return length(max(d,0.))+min(max(d.x,d.y),0.)-r;
}
