#version 430
in vec2 uv;out vec4 color;uniform sampler2D src;uniform mat4 inv,S0,S1;uniform sampler2DShadow sh0,sh1;uniform vec3 eye,sun;
float shadow(vec3 a){vec3 c=(S0*vec4(a,1)).xyz*.5+.5;vec3 b=(S1*vec4(a,1)).xyz*.5+.5;if(max(abs(c.x-.5),abs(c.y-.5))<.489)return texture(sh0,c);if(max(abs(b.x-.5),abs(b.y-.5))<.49)return texture(sh1,b);return .65;}
vec3 pos(vec2 t){return normalize(vec3((t-.5)*vec2(1.125,.6328125),-1.))*texture(src,t).a;}
void main(){vec2 px=2./textureSize(src,0);vec3 center=pos(uv);float d=length(center);float oc=0.;float light=0.;float rot=6.28318*fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
 if(d>.05 && d<68.){
 vec3 l=center-pos(uv-vec2(px.x,0)),r=pos(uv+vec2(px.x,0))-center,h=center-pos(uv-vec2(0,px.y)),g=pos(uv+vec2(0,px.y))-center;
 vec3 N=normalize(cross(abs(l.z)<abs(r.z)?l:r,abs(h.z)<abs(g.z)?h:g));
 for(int i=0;i<28;i++){float k=(float(i)+.5)/28.;float a=rot+2.39996*i;vec2 t=uv+vec2(cos(a)*.5625,sin(a))*min(.155,1.19/d)*(.017+.983*k*k);vec3 q=pos(t)-center;float b=length(q);oc+=max(0.,dot(q,N)/max(b,.0003)-.096)*(1.-smoothstep(.12,1.11,b));}
 oc=clamp(oc*.106,0.,.82)*(1.-smoothstep(42.,68.,d));}
 vec4 a=inv*vec4(2.*uv-1.,0.,1.);vec3 ray=normalize(a.xyz/a.w-eye);
 float L=min(d<.01?62.:d,62.);float step0=L/32.;if(eye.y>-47. && eye.y<88.){
 for(int j=0;j<32;j++){vec3 w=eye+ray*(float(j)+rot*.15915)*step0;light+=shadow(w)*exp(-max(w.z,0.)*.172);}
 light*=step0*.0058*(.12+3.5*pow(max(dot(ray,sun),0.),6.))*smoothstep(-47.,-23.,eye.y)*(1.-smoothstep(78.,88.,eye.y));}
 color=vec4(oc,light,d,1.);}
