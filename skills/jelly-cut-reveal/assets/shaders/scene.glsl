// A downstroke plants the blade on a fixed line. Only the struck group is
// subdivided, followed by colour uptake and a local, damped elastic release.
uniform vec2 shutterTravel;
uniform int shutterTaps;
void main(){
    vec2 uv=gl_FragCoord.xy*pixel/canvas;
    vec2 p=(uv-.5)*canvas;
    vec3 timber=textureLod(board,uv,max(0.,log2(pixel))).rgb;
    int s=stage;
    float geometry=0., dye=0.;
    vec2 dent=vec2(0.),place=p;
    if(playing!=0){
        float reach=dot(abs(normal),bounds);
        float cell=2.*reach/float(drops);
        float position=dot(p,normal);
        float group=clamp(floor((position+reach)/cell),0.,float(drops-1));
        float line=(group+.5)*cell-reach;
        if(spacing<cell) line-=.5*spacing;
        float across=position-line;
        float axial=dot(p,tangent)/dot(abs(tangent),bounds);
        float radial=sat(abs(across)/cell);
        float age=beat-group;
        float lag=.025*(1.-axial)+.28*radial;
        float localAge=age-lag;
        geometry=smoothstep(-.113,.139,localAge);
        if(s>=2){
            vec2 child=clamp(floor((p/(2.*bounds)+.5)*cells(s+1)),vec2(0.),cells(s+1)-1.);
            float delay=hash21(child+float(s)*.71)*.083;
            dye=smoothstep(.048+delay,.393+delay,localAge);
        }
        float span=min(182.,cell*.22);
        float press=bell((age+.048)/.151);
        float relaxation=max(0.,age-.028);
        float release=sin(relaxation*16.5)*exp(-6.15*relaxation);
        float strength=(1.-smoothstep(3.,11.,float(s)))*(1.-smoothstep(.48,.668,age));
        float force=(press-.82*release)*strength*bell(across/span);
        dent=-normal*(.295*across/span)*force;
        place-=normal*sign(across)*smoothstep(0.,span*.39,abs(across))*min(19.,span*.16)*force;
        place-=tangent*axial*11.5*force;
    }
    vec2 texcoord=.5+p/(2.*bounds);
    vec3 ink=pigment(s,texcoord);
    if(dye>0.) ink=mix(ink,pigment(s+1,texcoord),dye);
    vec3 c;
    if(geometry<=0.) c=piece(place,timber,ink,s,dent,1.);
    else if(geometry>=1.) c=piece(place,timber,ink,s+1,dent,1.);
    else c=mix(piece(place,timber,ink,s,dent,1.),
               piece(place,timber,ink,s+1,dent,geometry),s<6?smoothstep(0.,.25,geometry):geometry);
    if(playing!=0){
        // Short exposure only while moving the raised knife. Preserve a sharp
        // table, tile geometry and portrait at all times.
        if(shutterTaps<=1) c=knifeLayer(c,p);
        else if(abs(dot(p-origin,normal))<465.){
            vec3 moving=vec3(0.);
            for(int j=0;j<shutterTaps;++j){
                float offset=(float(j)+.5)/float(shutterTaps)-.5;
                moving+=knifeLayer(c,p+offset*shutterTravel);
            }
            c=moving/float(shutterTaps);
        }
    }
    color=vec4(c,1.);
}
