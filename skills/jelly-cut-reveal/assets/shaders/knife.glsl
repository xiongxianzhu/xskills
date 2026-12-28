// Orthographic, edge down. q.x=0 is the common axis of the point, spine,
// forged neck, full tang and grip. q.y is the distance from the point.
const float lengthK=1900.;
float spineRadius(float v) {
    float u=clamp(v/lengthK,0.,1.);
    return (4.25+15.7*u*(1.32-.32*u)) * (1.-exp(-max(v,0.)/28.));
}
float neckRadius(float y) {
    return 19.95+49.05*smoothstep(-5.,146.,y);
}
float scaleRadius(float y) {
    return 69.-8.*bell((y-285.)/87.)+8.*bell((y-528.)/149.)
             +13.*smoothstep(690.,913.,y);
}
float spineShape(vec2 q) {
    float y=q.y-lengthK;
    float r=q.y<lengthK ? spineRadius(q.y) : neckRadius(y);
    return max(abs(q.x)-r,max(-q.y,y-192.));
}
float gripShape(vec2 q) {
    float y=q.y-lengthK;
    return max(174.-y,boxDist(vec2(q.x,y-563.),vec2(scaleRadius(y),427.),52.));
}
float steelShape(vec2 q) {
    return min(spineShape(q),gripShape(q));
}
vec3 iceSteel(float v) {
    return vec3(.028,.028,.033)+vec3(.921,.958,1.)*v;
}
float bladeLightSide(){
    return dot(normal,vec2(.63,.78))<0. ? -1.:1.;
}
// Polished spine. A narrow pair of chamfers faces two different studio flags.
// Only the reflected environment changes, never the outline or blade angle.
vec3 topSpine(vec2 q,vec2 p) {
    float y=q.y/lengthK;
    float r=max(1.,spineRadius(q.y));
    float x=q.x*bladeLightSide()/r;
    float k=glint*.26+dot(tangent,vec2(.22,.19));
    float v=y+.05*x+.11*lift;
    float broad=.10*sin(8.1*v+3.*k)+.067*cos(19.5*v+5.*k);
    float panel=bell((v-.43-.22*sin(4.*k))/ .106)
              +.79*bell((v-.885-.16*cos(5.*k))/.059);
    float rim=1.-smoothstep(.56,.80,abs(x));
    float l=.60+broad+.29*panel+.205*bell((x+.31)/.29)
        -.285*bell((x-.452)/.173)+.113*bell((x-.005)/.108);
    l=mix(x<0.?.96+.07*panel:.19+.31*panel+.118*sin(9.*v+k),l,rim);
    l+=.191*bell((x-.85)/.070)-.255*bell((x+.955)/.055);
    l+=.032*(n2(q*vec2(.68,.007))-.5)+.016*(hash21(floor(q))-.5);
    vec2 look=p+normal*(52.+105.*lift)*sign(q.x);
    float onGel=1.-smoothstep(-82.,88.,boxDist(look,bounds,56.));
    vec3 bounce=mix(textureLod(board,look/canvas+.5,4.).rgb,jellyColor,onGel);
    vec3 tint=mix(vec3(1.),bounce*1.07,(1.-rim)*.24);
    return iceSteel(l)*tint;
}
vec3 curvedSteel(float x,float k) {
    float v=.328+.466*bell((x+.452)/.342)+.49*bell((x-.711)/.164)
        +.302*bell((x+.681)/.121)-.208*bell((x-.341)/.178)
        +.146*bell((x+.056)/.114)-.181*bell((abs(x)-.989)/.033);
    return iceSteel(v+k);
}
vec3 forgedNeck(vec2 q,vec2 p) {
    float y=q.y-lengthK;
    float x=q.x*bladeLightSide()/neckRadius(y);
    vec3 c=curvedSteel(x,.169*bell((y-77.)/38.)-.127*bell((y-126.)/19.)
              +.168*bell((y-169.)/4.)-.234*bell((y-154.)/3.));
    c=mix(c,(c+.16)*vec3(1.,.798,.526),band(y,156.,165.,1.2));
    c*=1.-.663*bell((y-189.)/2.5);
    c+=.013*(hash21(floor(q))-.5);
    return mix(topSpine(q,p),c,smoothstep(-1.,38.,y));
}
vec3 ebonyTang(vec2 q) {
    float y=q.y-lengthK;
    float r=scaleRadius(y);
    float x=q.x*bladeLightSide()/r;
    float e=-gripShape(q);
    float v=q.x+4.6*sin(.012*y)+6.*sin(.0063*y+.7*x)+7.*n2(q*vec2(.031,.009));
    float line=n2(vec2(v*.241,y*.007));
    float fibre=n2(vec2(v*.79,y*.029));
    float grain=.48*line+.21*fibre+.31*n2(vec2(v*.052,y*.002));
    vec3 wood=mix(vec3(.055,.039,.032),vec3(.231,.159,.102),grain);
    wood+=.010*sin(v*.29)+.029*(hash21(floor(q))-.5);
    wood+=vec3(.957,.942,.906)*(.087*bell((x+.445)/.292)
           +.095*bell((x+.72)/.117)+.049*bell((x-.815)/.053));
    wood*=.51+.49*smoothstep(1.,13.,e);
    wood+=vec3(.084,.068,.058)*bell((e-4.)/1.61);
    // Narrow full tang runs through both scales. Brass pins are flush.
    float tg=abs(q.x)-8.8;
    wood*=1.-.57*bell((tg-1.6)/2.1);
    vec3 tang=curvedSteel(q.x*bladeLightSide()/10.,.102+.068*cos(.015*y));
    vec3 c=mix(wood,tang,1.-smoothstep(-.95,.95,tg));
    vec2 b=vec2(abs(q.x)-39.,y-(y<552.?321.:788.));
    float d=length(b);
    vec3 pin=vec3(1.,.826,.561)*(.73-.121*b.y/8.+.19*cos(d*.68)+.077*sin(b.x*.37));
    pin+=.23*bell((d-6.3)/1.3);
    c*=1.-.56*bell((d-8.9)/1.64);
    return mix(c,pin,1.-smoothstep(7.1,8.4,d));
}
// Estimate the penumbra of an upright blade under a broad source. The lowest
// point casts a thin contact shade, the spine and handle a lifted soft shade.
float penumbra(vec2 q,vec2 dir,float z) {
    float d=steelShape(q-dir*z);
    float s=3.+z*.89;
    return 1.-smoothstep(-s,s,d);
}
vec3 knifeLayer(vec3 c,vec2 p) {
    vec2 q=vec2(dot(p-origin,normal),dot(p-origin,tangent));
    if(abs(q.x)>425.||q.y< -360.||q.y>lengthK+1390.) return c;
    vec2 lightdir=vec2(.54,.74);
    vec2 dir=vec2(dot(lightdir,normal),dot(lightdir,tangent));
    float table= smoothstep(-27.,47.,boxDist(p,bounds,52.));
    float handle=smoothstep(lengthK-73.,lengthK+154.,q.y);
    float d=steelShape(q);
    float low=2.+99.*lift+22.*table+53.*handle;
    float depth=(13.+53.*smoothstep(-28.,555.,q.y))*(1.-handle)+28.*handle;
    float near=penumbra(q,dir,low);
    float middle=penumbra(q,dir,low+.36*depth);
    float high=penumbra(q,dir,low+depth);
    float contact=exp(-max(0.,d)/(6.+low*.16))*exp(-low*.027);
    float shadow=(.194*near+.185*middle+.127*high)*(1.-.55*lift)+.222*contact;
    c*=1.-vec3(.966,.993,1.)*shadow;
    if(d>pixel) return c;
    vec3 body;
    if(q.y<=lengthK) body=topSpine(q,p);
    else if(q.y<lengthK+191.) body=forgedNeck(q,p);
    else body=ebonyTang(q);
    return mix(c,body,1.-smoothstep(-.59*pixel,.59*pixel,d));
}
