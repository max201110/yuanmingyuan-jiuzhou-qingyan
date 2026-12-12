#version 430
in vec2 uv;out vec4 color;uniform sampler2D src,grain,occlusion;uniform sampler3D lut;uniform mat4 inv;uniform vec3 eye,sun;uniform float T,focus;
void main(){vec4 a=inv*vec4(2.*uv-1.,0.,1.);vec3 ray=normalize(a.xyz/a.w-eye);float cs=max(dot(ray,sun),0.);vec4 b=texture(src,uv);float d=b.a<.001?600.:b.a;vec2 px=1./textureSize(src,0);
 float f=clamp(abs(1./d-1./focus)*.0054,0.,.006);vec3 col=b.rgb;float weights=1.;
 if(f>.29*px.y){for(int i=1;i<=16;i++){float angle=float(i)*2.39996;vec4 r=texture(src,uv+vec2(cos(angle)*.5625,sin(angle))*f*sqrt(float(i)/16.));float weight=smoothstep(.43,.93,r.a/d);col+=weight*r.rgb;weights+=weight;}col/=weights;}
 if(b.a<.001){float k=smoothstep(-.11,.52,ray.z);col=mix(vec3(1.51,1.49,1.187),vec3(.311,.594,.814),k);vec2 u=ray.xy/(max(ray.z,.03)+.21);float cloud=texture(grain,u*.084+T*.00013).r*.54+texture(grain,u*.19).g*.31+texture(grain,u*.473).b*.15;col+=.26*(cloud-.5)*k+vec3(1.,.646,.31)*(pow(cs,7.)*1.5+pow(cs,82.)*4.7+pow(cs,3200.)*85.);}
 vec2 ao=vec2(0.);float total=.00001;
 for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){
 vec3 s=texture(occlusion,uv+vec2(x,y)*px*2.1).rgb;float w=1./(1.+abs(b.a-s.z)*14.);ao+=s.xy*w;total+=w;}
 ao/=total;col=col*(1.-ao.x)+vec3(1.,.758,.454)*ao.y;
 float exposure=1.15+.76*smoothstep(8.,11.,T)*(1.-smoothstep(12.,14.,T))+.095*smoothstep(18.,21.,T)*(1.-smoothstep(24.,26.,T));col=col*exposure*(1.-.48*dot(uv-.5,uv-.5));col+=vec3(1.,.73,.433)*pow(cs,13.)*.015;
 vec3 fuv=clamp((log2(max(col,vec3(.00025)))+12.)/19.,0.,1.);vec3 c=texture(lut,(fuv*63.+.5)/64.).rgb;c=(c-.42)*1.13+.405;c=mix(vec3(dot(c,vec3(.213,.715,.072))),c,1.05);color=vec4(c,1.);}
