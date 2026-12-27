// The four channels set plan fillet, meniscus width, half clearance and pigment.
const vec4 material[15]=vec4[15](
    vec4(212.,166., 0.,0.), vec4(156.,115.,18.,0.), vec4(128.,95.,17.,0.),
    vec4(76.,59.,11.,.148), vec4(59.,46.,10.,.316),
    vec4(38.,29.,6.6,.487), vec4(30.,23.,5.5,.642),
    vec4(19.,14.,3.6,.753), vec4(15.,11.,2.8,.845),
    vec4(9.3,7.4,1.8,.911), vec4(7.3,5.6,1.28,.96),
    vec4(4.4,3.5,.70,.986),vec4(3.,2.55,.43,.998),
    vec4(2.15,1.55,.35,1.),vec4(1.88,1.30,.32,1.)
);
uniform vec2 gridSizes[15];
vec2 cells(int s){ return gridSizes[s]; }
float portraitFit(){
    return smoothstep(.04,.44,1.-min(bounds.x,bounds.y)/max(bounds.x,bounds.y));
}
vec3 focus(vec2 uv){
    if(pixel==1.) {
        ivec2 dim=textureSize(reference,0);
        return texelFetch(reference,clamp(ivec2(uv*vec2(dim)),ivec2(0),dim-1),0).rgb;
    }
    return textureLod(reference,uv,log2(pixel)).rgb;
}
// Each generation has its own area integrals, sampled at the cell, never at a
// global point. Only the late generations resolve fine photographic detail.
vec3 pigment(int s, vec2 uv) {
    if(s<3) return jellyColor;
    vec2 grid=cells(s);
    vec2 index=clamp(floor(uv*grid),vec2(0),grid-1.);
    vec3 flatColor=texelFetch(pigments,ivec3(index,s),0).rgb;
    float variation=hash21(index+grid*.71);
    if(s==14) {
        // Keep each tile's colour integral, a separate patch of detail and its own glaze.
        vec2 inCell=clamp(uv*grid-index,vec2(0.),vec2(1.));
        vec2 patch=(index+inCell)/grid;
        return mix(flatColor,focus(patch),.90+.048*portraitFit())*(.988+.024*variation);
    }
    float amount=material[s].w;
    float stain=amount+(.17*variation-.07)*amount*(1.-amount);
    vec3 colorant=flatColor;
    if(s>=6){
        // Bring in successively finer frequency bands inside already sliced areas.
        const float detail[8]=float[8](.139,.31,.564,.722,.80,.83,.86,.88);
        const float scale[8]=float[8](5.94,4.84,3.78,2.95,2.12,1.48,.86,.22);
        float lod=max(log2(pixel),scale[s-6]+(variation-.5)*.42);
        vec3 finer=textureLod(reference,uv,lod).rgb;
        colorant=mix(flatColor,finer,detail[s-6]);
    }
    return mix(jellyColor,colorant,stain);
}
// Small inclusions at different depths. A bright interior reflection sits
// opposite the specular point of each tiny trapped air sphere.
float bubbles(vec2 uv, float space, float limit, float seed) {
    vec2 t=uv/space+vec2(seed,19.734);
    vec2 j=floor(t);
    if(hash21(j-32.75)>limit) return 0.;
    vec2 center=vec2(hash21(j+4.34),hash21(j+13.23))*.71+.145;
    float rr=.013+.074*pow(hash21(j+8.71),3.);
    vec2 r=(fract(t)-center)/rr;
    float a=length(r);
    float power=rr*space;
    float softness=pixel/power;
    float ring=bell((a-.77)/(.21+softness*.59));
    return min(1.,power/(1.7*pixel))*(.109*ring*dot(r,vec2(.67,.86))
           -.064*bell((a-.63)/(.31+softness*.47))
           +.47*bell(length(r+vec2(.41,.43))/(.24+softness*.34))
           +.155*bell(length(r-vec2(.27,.33))/(.37+softness*.34)));
}
// Soft box, broad skylight and two narrow bounce cards reflected in a gel cap.
float softbox(vec2 v) {
    vec2 m=mat2(.985,.173,-.173,.985)*v;
    float soft=.184*bell((m.y+.125)/.094)*bell((m.x+.12)/.202);
    soft+=.083*bell((m.y+.092)/.13)*bell((m.x+.15)/.25);
    soft+=.245*band(m.x,-.33,-.070,.026)*band(m.y,-.179,-.146,.017);
    soft+=.21*bell((v.y+.244-.064*v.x)/.038)*bell((v.x+.191)/.237);
    soft+=.45*bell((v.x+.311-.12*v.y)/.027)*bell((v.y+.12)/.24);
    soft+=.48*bell((v.y+.37+.24*v.x)/.017)*bell((v.x+.10)/.207);
    soft+=.53*bell((v.x+.48-.18*v.y)/.018)*bell((v.y+.18)/.17);
    soft+=.224*bell((v.y-.56-.07*v.x)/.025)*bell((v.x-.19)/.285);
    soft+=.168*bell((v.x-.38-.11*v.y)/.047)*bell((v.y-.073)/.32);
    soft+=.33*bell((v.x-.58+.18*v.y)/.016)*bell((v.y+.142)/.148);
    return soft;
}
vec3 piece(vec2 p, vec3 wood, vec3 paint, int s, vec2 dent,float formed){
    vec4 prop=material[s];
    float radius=prop.x,bevel=prop.y,gap=prop.z;
    float volume=1.-smoothstep(4.,13.75,float(s));
    float envelope=boxDist(p,bounds,radius);
    float outer=max(0.,envelope);
    float flatness=.20+.80*volume;
    float shadeWide=1.-smoothstep(-139.,186.,boxDist(p-vec2(52.,68.)*flatness,bounds,radius+3.));
    float shadeMid=1.-smoothstep(-71.,78.,boxDist(p-vec2(27.,32.)*flatness,bounds,radius));
    float ao=exp(-outer/(9.+9.*volume));
    vec3 base=wood*(1.-flatness*(vec3(.136,.164,.171)*shadeWide+
                 vec3(.123,.147,.152)*shadeMid+vec3(.179,.219,.211)*ao));
    float sun=1.-smoothstep(-80.,105.,boxDist(p-vec2(64.,91.),bounds,radius));
    base+=pow(jellyColor,vec3(2.))*.142*sun*volume*bell((outer-54.)/32.);
    if(envelope>pixel) return base;
    float cutAlpha=1.-smoothstep(-.48*pixel,.48*pixel,envelope);

    vec2 grid=cells(s);
    vec2 stepSize=2.*bounds/grid;
    vec2 id=clamp(floor((p+bounds)/stepSize),vec2(0),grid-1.);
    vec2 lo=step(.5,id)*gap,hi=step(id+.5,grid-1.)*gap;
    int axis=(s+1)%2;
    bool leftHalf=mod(id[axis],2.)<.5;
    if(formed<1. && s<=6){
        // The incision widens from the spine outwards. The original corners
        // retain their shape while the newly cut corners spring into a fillet.
        if(leftHalf) hi[axis]*=formed;
        else lo[axis]*=formed;
    }
    vec2 halfSize=stepSize*.5-(lo+hi)*.5;
    vec2 q=p+bounds-(id+.5)*stepSize-(lo-hi)*.5;
    vec2 r=q/halfSize;
    float rnd=hash21(id+grid*1.072);
    float scale=mix(1.,.962+.076*rnd,smoothstep(1.,4.,float(s)));
    if(formed<1. && s<=6){
        float newEdge=smoothstep(-.39,.39,(leftHalf?1.:-1.)*r[axis]);
        radius=mix(mix(material[s-1].x,1.,newEdge),radius,formed);
        bevel=mix(mix(material[s-1].y,1.,newEdge),bevel,formed);
    }
    radius=min(radius*scale,.78*min(halfSize.x,halfSize.y));
    bevel=min(bevel*scale,radius*.87);
    vec2 f=abs(q)-halfSize+radius;
    float dist=length(max(f,0.))+min(0.,max(f.x,f.y))-radius;
    vec2 dir=sign(q)*(max(f.x,f.y)>0. ? normalize(max(f,0.)):
                         (f.x>f.y?vec2(1,0):vec2(0,1)));
    // A fine recessed joint and one bevel per tile persist through the hold.
    vec3 mosaic=paint;
    if(s>=10){
        float edge=max(.0,-dist);
        float lit=dot(dir,vec2(-.61,-.79));
        float rim=bell((edge-.64)/(.62+.12*pixel));
        float joint=1.-smoothstep(-pixel*.61,pixel*.61,dist);
        vec3 tile=paint*(1.+.028*dot(-r,vec2(.49,.65))*(1.-prop.w*.67));
        tile+=max(0.,lit)*rim*(.056+.109*(1.-paint));
        tile-=max(0.,-lit)*rim*paint*.105;
        vec3 seam=paint*.746+vec3(.018,.016,.012);
        vec3 enamel=mix(mix(seam,tile,joint),paint,.23*portraitFit());
        mosaic=mix(base,enamel,cutAlpha);
        if(s>=12) return mosaic;
    }
    vec2 plane=p/bounds;
    vec2 wave=vec2(n2(p*.0035+715.),n2(p*.0041-130.))-.5;
    wave+=.34*vec2(n2(p*.0118+33.),n2(p*.0105-91.))-.17;
    float d=max(-dist,0.)/bevel*(1.+.068*wave.x-.054*wave.y);
    float liftEdge=pow(sat(1.-d),1.72);
    float meniscus=sat(liftEdge+.005*bell((d-1.)/.2));
    vec2 bulge=r*(.085+.066*r*r)+.019*wave;
    vec2 slope=mix(bulge,dir,meniscus)+dent*volume;
    vec3 N=normalize(vec3(slope,sqrt(max(.001,1.-dot(slope,slope)))));
    vec3 ray=refract(vec3(0,0,-1),N,1./1.353);
    float path=(1.13-.61*meniscus)/max(.45,-ray.z);
    vec2 refracted=p+ray.xy*path*min(bevel*2.2,238.);
    vec3 timber=textureLod(board,refracted/canvas+.5,1.46).rgb;
    vec3 light=normalize(vec3(-.62,-.87,1.36));
    vec2 radiance=mix(dir,r,smoothstep(.54,1.19,d));
    float facing=dot(light.xy,radiance);
    float diffuse=dot(N,light)-light.z;
    vec2 v=N.xy+.087*plane+.016*wave+.024*(rnd-.5);
    float spec=softbox(v);
    float fresnel=pow(1.-N.z,2.45);
    float dispersion=bell((d-.13)/.082);
    float foot=bell((d-.062)/.033);
    float internal=bell((d-.36-.042*wave.x)/.19);
    float lightPool=bell((d-.47-.047*wave.y)/.167);
    float bounced=bell((d-.245-.019*wave.x)/.036);
    float caustic=(.5-.46*facing)*(.115*lightPool+.154*bounced+.248*foot);
    float luminosity=1.-.114*path+.034*plane.y+.016*plane.x;
    float refraction=(.38*diffuse-.112*meniscus-.184*dispersion+.036*internal);
    vec3 body=paint*luminosity;
    body+=.326*(timber-vec3(.923,.845,.752))+.016*wave.x+.010*wave.y;
    body+=.041*vec3(.39,.40,.43)*bell((plane.y-.20)/.69);
    vec3 absorb=vec3(1.)-paint;
    body-=absorb*(.14+.24*meniscus+.156*dispersion+.091*internal);
    body+=paint*refraction;
    body+=caustic*(paint+.28)+.125*paint*bell((d-.98)/.57)*(.54-.6*facing);
    // Light focussed through the rounded wall onto the lower lip.
    float corner=abs(dir.x*dir.y)*2.;
    float ribs=n2(p/52.)-.5;
    float prism=bell((d-.201+.035*wave.y-.021*ribs-.064*corner)/.024)
                +.46*bell((d-.083-.011*ribs)/.016);
    body+=prism*vec3(.224,.216,.196)*(.64+wave.x*.44+corner*.65);
    body+=vec3(.088,.082,.07)*bell((d-.55)/.38)*corner;
    body-=vec3(.093,.091,.095)*bell((d-.033)/.023);
    body=mix(body,vec3(.95,.938,.91),fresnel*.76);
    float wetGlint=.33*bell((v.y+.165+.25*v.x)/.007)*bell((v.x+.179)/.081);
    float nearKnife=smoothstep(.025,.125,length(dent));
    // Soft shoulder for white gelatin. Leave headroom for the wet highlight.
    vec3 shoulder=max(body-.852,vec3(0.));
    body=min(body,vec3(.852))+.091*(1.-exp(-shoulder/.091));
    float sheen=spec*.34+wetGlint*.73;
    body=mix(body,vec3(1.),1.-exp(-sheen*(1.-nearKnife*.36)*6.8));
    body+=.077*bell((d-.121)/.022)*(.37+.64*facing);
    if(s<=7 && dist<=0.){
        vec2 field=mix(p,refracted,.55);
        float air=bubbles(field,103.,.29,1.7)+bubbles(field,49.,.158,7.33)
                 +bubbles(field,27.,.119,-15.);
        body+=air*.91*smoothstep(.10,.62,d);
    }
    // Transmission and ambient occlusion in the cut, open to the tabletop.
    float outside=smoothstep(-radius*.98-.01,0.,envelope);
    float channel=1.-smoothstep(0.,gap*2.68+.01,dist);
    vec3 inside=mix(wood*vec3(.79,.71,.75),paint*.70,.42);
    inside*=1.-.28*channel;
    inside=mix(inside,wood*vec3(.79,.74,.70),smoothstep(1.56*gap,4.7*gap+.001,dist));
    if(s<5){
        vec2 edgeToGrid=abs(abs(q)-halfSize);
        float intersection=length(max(vec2(0.),radius-edgeToGrid));
        inside+=vec3(.087,.077,.064)*bell((intersection-radius)*.044)*smoothstep(6.,26.,dist);
    }
    vec3 floorColor=mix(inside,base,outside);
    float a=1.-smoothstep(-.57*pixel,.57*pixel,dist);
    float strength=1.-smoothstep(1.,12.75,float(s));
    float lines=1.-smoothstep(5.,13.85,float(s));
    vec3 pigmented=mix(paint,body,strength);
    vec3 tile=mix(floorColor,pigmented,a);
    vec3 clean=mix(base,paint,cutAlpha);
    return mix(mix(clean,tile,lines),mosaic,smoothstep(9.,12.,float(s)));
}
