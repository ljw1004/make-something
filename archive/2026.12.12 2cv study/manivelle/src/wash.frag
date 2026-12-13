#version 330
uniform sampler2D form,paint;
uniform float px, magnify;
uniform bool simple;
out vec4 result;
float hash(vec2 p){
    vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
    vec2 f=fract(p),i=floor(p);
    f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
vec2 uv(vec2 p){return p*px/vec2(textureSize(form,0));}
vec4 get(vec2 p){return texture(form,uv(p));}
float ruling(vec2 p,vec2 d,float w,float interval){
    float along=dot(p,d);
    float v=dot(p,vec2(-d.y,d.x))/interval;
    v+=.20*noise(.11*p)+.42*noise(.034*p)+.07*sin(.22*along);
    float edge=abs(fract(v)-.5);
    return (1.-smoothstep(w*.25,w,edge))*smoothstep(.12,.55,noise(vec2(floor(v)*131.3,along*.066)));
}
void main(){
    vec2 q=gl_FragCoord.xy/px;
    vec2 p=q+vec2(noise(q*.15)-.5,noise(q*.12+27.)-.5)*.87;
    vec4 a=get(p);
    if(a.w==0.) {result=vec4(0.);return;}
    vec3 n=a.xyz;
    vec4 ink=texture(paint,uv(p));
    vec3 l=normalize(vec3(-.46,.82,.49));
    float key=dot(n,l);
    float pen=0.,crease=0.,pool=0.,occ=0.;
    float grain=hash(floor(q*1.5))-.5;
    float paper=noise(q*.63)*.23+noise(q*.13)*.32+noise(.035*q)*.33+noise(q*.011)*.12-.5;
    float width=1.75+paper*2.7+.4*grain;
    for(int i=0;i<8;i++){
        float theta=float(i)*.785398;
        vec2 dir=vec2(cos(theta),sin(theta));
        vec4 b=get(p+dir*width);
        float dz=(a.w-b.w)*magnify;
        if(b.w==0.) pen=1.;
        else if(dz>7. && dot(n,vec3(dir*width,-dz)) < -2.) pen=max(pen,.88);
        vec4 c=get(p+dir*.94);
        if(c.w>0.){
            crease=max(crease,1.-smoothstep(.54,.89,dot(c.xyz,n)));
            if(abs(c.w-a.w)*magnify>4. && abs(dot(n,vec3(dir*.94,(c.w-a.w)*magnify)))>1.7) crease=1.;
        }
        vec4 e=get(p+dir*4.);
        if(e.w==0.||abs(e.w-a.w)*magnify>9.)pool+=.125;
        for(int j=1;j<=3;j++){
            float range=float(j*j)*4.5;
            vec4 s=get(p+dir*range);
            float z=(s.w-a.w)*magnify;
            float h=dot(n,normalize(vec3(dir*range,z)));
            occ+=clamp(h-.09,0.,1.)*(1.-smoothstep(48.,132.,abs(z)))/24.;
        }
    }
    if(simple){result=vec4(ink.rgb*(.67+.32*key),1.);return;}
    float lit=clamp(.43+.49*key-1.12*occ+.102*paper,0.,1.);
    vec3 dark=mix(vec3(.105,.089,.138),ink.rgb,.42);
    vec3 col=mix(dark,ink.rgb,smoothstep(.04,.66,lit));
    vec3 parchment=vec3(1.,.965,.849);
    col=mix(col,parchment,.61*smoothstep(.55,1.,lit));
    float highlight=dot(n,normalize(vec3(-.31,.59,.84)));
    float gleam=.6*smoothstep(.9,.997,highlight)+.57*smoothstep(.974,1.,highlight);
    gleam+=.33*smoothstep(.96,1.,dot(n,normalize(vec3(.89,.18,.36))));
    col=mix(col,parchment,clamp(gleam*ink.w+max(0.,paper-.15)*.55,0.,1.));
    // Scraped paper and little pools where washes dry against the outline.
    col+=paper*.122+grain*.074-.12*pool;
    float h=ruling(p,vec2(.47,.883),.19,4.1)*(1.-smoothstep(.19,.53,lit));
    h+=ruling(p,vec2(.91,-.415),.153,4.9)*(1.-smoothstep(.04,.22,lit));
    vec3 sepia=vec3(.112,.083,.075)+vec3(.065,.086,.13)*lit;
    col=mix(col,sepia,clamp(.84*h,0.,.96));
    col=mix(col,sepia,max(pen,crease*.82)*clamp(.89+paper+grain*.26,.49,1.));
    if(ink.w==0.) col=ink.rgb;
    result=vec4(col,1.);
}
