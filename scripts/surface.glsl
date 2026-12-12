#version 430
in vec3 p;flat in int m;out vec4 color;
uniform vec3 eye,sun,base[25];uniform mat4 S0,S1;uniform sampler2DShadow sh0,sh1;uniform sampler2D rand,ref;uniform int reflecting;uniform float T;
float sat(float x){return clamp(x,0.,1.);}
float noise(vec2 a){return texture(rand,a/512.).r-.5;}
float fb(vec2 a){return noise(a)+.52*noise(a*2.18)+.28*noise(a*4.83)+.17*noise(a*9.7)+.12*noise(a*21.7);}
float occl(sampler2DShadow d,vec3 a){float r=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)r+=texture(d,a+vec3(vec2(i,j)*.000178,0.));return r/9.;}
float shadow(vec3 a){vec3 c=(S0*vec4(a,1)).xyz*.5+.5;vec3 b=(S1*vec4(a,1)).xyz*.5+.5;if(max(abs(c.x-.5),abs(c.y-.5))<.489)return occl(sh0,c);if(max(abs(b.x-.5),abs(b.y-.5))<.49)return occl(sh1,b);return .83;}
void main(){
 vec3 n=normalize(cross(dFdx(p),dFdy(p))),v=normalize(eye-p);float D=length(eye-p);if(reflecting==1&&p.z<.01)discard;
 if(m==8){vec2 q=p.xy*vec2(.87,8.);float r=fb(q+T*vec2(.42,.83))+.47*fb(q*2.1-T*.62);vec2 a=gl_FragCoord.xy/(2.*textureSize(ref,0));a+=vec2(r*.00155,r*.011)*min(1.,19./D+.23);vec4 b=texture(ref,a);vec3 sky=vec3(1.82,1.77,1.51)-v.z*vec3(1.,.77,.36);vec3 col=b.rgb;float far0=smoothstep(28.,125.,max(b.a,eye.y>78.?155.:0.));vec3 nearCol=col;
 for(int i=1;i<=6;i++){float t=float(i)*2.39996;vec4 cc=texture(ref,a+vec2(cos(t)*.00065,sin(t)*.0021)*sqrt(float(i))*(.35+far0));nearCol+=cc.rgb;}
 col=mix(col,nearCol/7.,.3+.66*far0);col=mix(col,vec3(.51,.676,.685),far0*.16);float L=pow(max(dot(reflect(-v,normalize(vec3(.04*r,.07*r,1))),sun),0.),340.);color=vec4(mix(col*vec3(.77,.86,.87),vec3(.033,.11,.092),.16+.77*v.z)+.013*r+L*5.,D);return;}
 vec3 c=base[m];vec3 normal=abs(n);vec2 q=(normal.z>.62?p.xy:(normal.x>normal.y?p.yz:p.xz));float stain=fb(q*2.2);float fine=fb(q*113.);float rough=.7;float spec=.055;float ao=1.;vec3 extra=vec3(0);
 if(m==1||m==0||m==20){
 vec2 size=m==1?vec2(.58,.33):(m==0?vec2(1.42,.77):vec2(100.));vec2 a=q/size;a.x+=mod(floor(a.y),2.)*.5;vec2 ij=floor(a);vec2 edge=min(fract(a),1.-fract(a))*size;float dist=min(edge.x,edge.y)+.003*fine;float width=max(.0005,length(fwidth(q))*.48);float grout=smoothstep(.002-width,.004+width,dist);
 if(m!=20){c*=.68+.32*grout+.23*noise(ij*47.4);c*=1.+.24*exp(-abs(dist-.006)*160.)*grout;c*=1.+.17*fb(q*18.);}
 c*=1.+.19*stain+.095*fine;rough=.53+.24*stain;if(m==1){c*=1.3;rough-=.15;}
 if(m==0&&p.z<.54)c*=.54+.37*p.z+stain*.16;}
 if(m==2||m==3||m==18||m==21||m==12){vec2 grain=abs(n.z)>.7?q.yx:q;float f=fb(grain*vec2(58.,1.05)+2.2*stain);c*=1.+.205*f+.11*stain+.05*fine;rough=.34+f*.16;spec=.055;if(m==18){c*=.52;rough=.84;}if(m==2)c*=.83+.33*smoothstep(1.2,2.,p.z);}
 if(m==11||m==9){c*=.82+.48*stain+.20*fine+.22*fb(q*14.);rough=.81-.55*sat(2.-p.z+stain);}
 if(m==4||m==5||m==16||m==23||m==24){rough=.21+.07*stain;spec=.19;c*=1.+.19*stain;if(m==23){rough=.087;spec=.45;}}
 if(m==15||m==6||m==13){rough=.37;spec=.31;c*=1.+.38*stain+.08*fine;}
 if(m==10||m==19||m==22){c*=.9+.26*fine+.37*stain;extra=.044*c;}
 if(m==14||m==7){c*=1.+.045*fine+.052*stain;extra=c*(m==14?.029:.008);}
 if(m==2 && normal.z<.12 && abs(abs(p.x)-20.)<2. && p.y<80. && p.z<4.38){
 vec2 mid=vec2(sign(p.x)*(20.+sign(abs(p.x)-20.)*1.64),round((p.y+4.)/3.5)*3.5-4.);vec2 dir=p.xy-mid;
 if(length(dir)<.162)n=normalize(vec3(dir,.0006));}
 if(m==1||m==0){vec2 slope=vec2(fb(q*19.+2.5),fb(q*21.+5.7));n=normalize(n+vec3(slope,.0)*(m==1?.087:.038));}
 if(m==14&&p.x<22.99){float z=(p.z-1.65)/3.;float a=abs(p.y-56.5);float fold=sin(30.*a-6.2*sin((1.-z)*4.)+9.1*pow(max(0.,1.-z),4.));c*=.7+.24*fold+.13*cos(13.*a);extra+=c*.067;}
 if(m==16||m==24){c*=vec3(.53,.92,.88);rough=.14;spec=.18;}
 if(m==15||m==13){c*=mix(vec3(.62,.75,.72),vec3(1.12,.79,.48),smoothstep(-.24,.16,stain));}
 if(m==2||m==21||m==3){float w=fb(q*vec2(15.,.8));c*=.91+.16*w+.076*sin(529.*q.x+12.*w+3.*stain);}
 if(m==18){vec2 bark=vec2((p.x+p.y)*14.,p.z*2.4);float w=fb(bark+stain*1.33);c*=vec3(.77,.73,.65)*(.75+.34*fb(q*5.)+.28*stain+.22*fb(bark*3.))*(.53+.68*smoothstep(-.36,.16,w));}
 if(m==11){float h=fb(q*7.+stain*1.5);c*=vec3(.70,.8,.84)*(.77+.54*h+.29*stain);c=mix(c,c*vec3(.41,.59,.19),1.-smoothstep(.93,1.5,p.z+.26*h));}
 if(m==19 && p.y>270.){c*=1.+.84*fb(q*.17);}
 if(m==16 && normal.z<.85){vec2 dir=p.xy-vec2(23.252,56.486);n=normalize(vec3(normalize(dir)*length(n.xy),n.z));}
 float lit=shadow(p+.011*n+.009*sun);float nl=max(0.,dot(n,sun));float nv=max(.001,dot(n,v));vec3 halfV=normalize(v+sun);float nh=max(dot(n,halfV),0.);float a2=pow(clamp(rough,.13,.93),4.);float specular=a2/(3.14159*pow(nh*nh*(a2-1.)+1.,2.));float F=spec+(1.-spec)*pow(1.-max(dot(halfV,v),0.),5.);
 float hall=min(abs(p.y),min(abs(p.y-38.),abs(p.y-69.)));
 float inside=(1.-smoothstep(3.4,8.45,hall))*(1.-smoothstep(10.,14.,abs(p.x)))*(1.-smoothstep(5.8,7.4,p.z));
 float cover=(1.-smoothstep(1.33,2.84,abs(abs(p.x)-20.)))*smoothstep(-6.,-3.,p.y)*(1.-smoothstep(79.,81.,p.y))*(1.-smoothstep(4.56,5.4,p.z));
 float wing=smoothstep(21.2,24.9,abs(p.x))*(1.-smoothstep(6.5,7.5,min(abs(p.y-56.5),abs(p.y-16.))))*(1.-smoothstep(4.86,5.86,p.z));
 float room=1.-smoothstep(6.84,7.,abs(p.y-56.5));
 ao*=1.-.83*inside;ao*=1.-.62*cover;ao*=1.-.94*wing;ao*=.65+.35*smoothstep(1.,2.15,p.z);
 if(m==0 && p.z<1.66){
 vec2 d=vec2(abs(abs(p.x)-20.)-1.64,mod(p.y+5.75,3.5)-1.75);ao*=.25+.75*smoothstep(.2,.88,length(d));
 float g=p.y<18.?4.2:3.8;vec2 h=vec2(mod(p.x,g)-g*.5,hall-6.35);ao*=.27+.73*smoothstep(.31,1.32,length(h));
 if(p.x>21.7 && room>.1){vec2 t=abs(p.xy-vec2(23.45,57.18));ao*=.18+.82*smoothstep(.025,.32,length(t-vec2(.397,1.075)));ao*=.19+.81*smoothstep(.0,.77,length(max(t-vec2(.33,1.),vec2(0))));c*=vec3(.68,.61,.53);}
 }
 if(m==1){float d=length(vec2(abs(p.x)-5.92,min(abs(p.y+11.),abs(p.y-27.))));ao*=.19+.81*smoothstep(.62,1.62,d);ao*=.58+.42*smoothstep(7.8,10.,hall);}
 if(m==2&&p.z>4.)ao*=.43+.57*smoothstep(.0,.76,abs(p.z-(cover>.3?4.63:6.87)));
 vec3 sky=mix(vec3(.18,.142,.104),vec3(.47,.597,.75),.5+.5*n.z);vec3 h=reflect(-v,n);
 vec3 beauty=c*sky*ao+extra+c*vec3(.08,.053,.036)*sqrt(ao)+vec3(1.,.702,.413)*lit*nl*4.27*(c+.29*min(vec3(F*specular),vec3(6.)));
 beauty+=vec3(.63,.77,.89)*ao*(1.-rough)*max(h.z,0.)*(spec*.32+.37*pow(1.-nv,4.));
 if(m==7)beauty*=.67+.27*smoothstep(2.,5.14,p.z)+.17*stain;
 if(m==2||m==21||m==16||m==15||m==13||m==3){float gleam=pow(max(0.,dot(h,normalize(vec3(-1.,-.2,.24)))),16.);beauty+=vec3(1.,.85,.64)*gleam*sqrt(ao)*(m==16?.9:m==15?.5:.13);}
 if(room>.0 && p.x>21.55 && p.x<30.3){vec3 local=vec3(22.02,56.65,3.1)-p;float beam=(.16+max(dot(n,normalize(local)),0.))*1.67/(1.37+dot(local,local));beauty+=vec3(1.,.794,.53)*c*beam*room*smoothstep(21.55,22.27,p.x)*(p.z<1.35?ao*1.9:1.);}
 if(m==16){float softbox=smoothstep(.83,.97,-h.x)*smoothstep(-.15,.15,h.z);beauty+=vec3(1.,.963,.84)*(.85*softbox+.145*pow(1.-nv,2.)+.049*max(n.z,0.));}
 if(m==21 && p.z>1.944 && p.z<1.96 && n.z>.8){vec2 tc=abs(p.xy-vec2(23.42,57.36));float edge=length(max(tc-vec2(.285,.59),vec2(.0)));beauty*=.24+.76*smoothstep(.01,.082,edge);beauty*=.20+.80*smoothstep(.09,.168,length(p.xy-vec2(23.252,56.486)));}
 if(m==23){beauty=mix(beauty,vec3(.135,.164,.18),pow(1.-nv,2.5));}
 float fog=1.-exp(-D*(.0035+.0033*exp(-max(p.z,0.)*.29)));vec3 mist=mix(vec3(.49,.625,.674),vec3(1.59,1.21,.71),pow(max(dot(-v,sun),0.),7.));
 if(p.y>150.){float f=fb(p.xz*.054+T*.0025);fog=mix(fog,1.,smoothstep(150.,250.,p.y)*clamp(.44+.21*f-.008*p.z,.02,.63));}
 if(p.y>138. && p.y<274.){
  float mistBank=smoothstep(138.,186.,p.y);
  float high=smoothstep(.52,8.8,p.z+1.27*fb(p.xy*.065));
  fog*=1.-mistBank*(.22+.39*high);
  if(m==4||m==5||m==12||m==2||m==3||m==7){fog*=.84;beauty*=.74;if(m==7)beauty+=vec3(.17,.096,.035);}
 }
 if(m==20 && abs(abs(p.x)-31.)<.32){float wet=fb(q*1.73+vec2(0.,-1.2));beauty*=.65+.35*smoothstep(1.62,2.31,p.z+.23*wet);beauty*=.53+.47*(1.-smoothstep(3.21,3.96,p.z+.058*wet));}
 if(D<60.)fog*=1.-.63*max(inside,wing);
 color=vec4(mix(beauty,mist,fog),D);
}
