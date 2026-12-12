import os,sys,json,time,subprocess as sp
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]);sys.path.insert(0,'packages')
import numpy as np, moderngl as gl, PyOpenColorIO as ocio
from PIL import Image
ctx=gl.create_standalone_context(require=430);print(ctx.info['GL_RENDERER'],flush=True)
full='--movie' in sys.argv
variant='preview60' if '--preview60' in sys.argv else 'cinema24' if '--cinema24' in sys.argv else 'master60' if '--master60' in sys.argv else ''
fps=60 if variant.endswith('60') else 24
W,H=(1920,1080) if variant=='preview60' else (3840,2160) if full or '--4k' in sys.argv else (1280,720)
poses=np.load('cam.npy');pal=(np.array([list(bytes.fromhex(x)) for x in json.load(open('palette.json'))],'f')/255)**2.2
L=64;cfg=ocio.Config.CreateFromFile(os.getenv('JZ_OCIO', 'D:/blender/5.3/datafiles/colormanagement/config.ocio'));proc=cfg.getProcessor('scene_linear','sRGB','AgX',ocio.TRANSFORM_DIR_FORWARD).getDefaultCPUProcessor();v=np.exp2(np.linspace(-12,7,L));lut=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1)[:,:,:,::-1].astype('f').copy();proc.applyRGB(lut.reshape(-1,3));lookup=ctx.texture3d((L,L,L),3,lut,dtype='f4');lookup.repeat_x=lookup.repeat_y=lookup.repeat_z=False;lookup.use(5)
noise=ctx.texture((512,512),4,np.random.default_rng(136).integers(0,256,(512,512,4),dtype='u1'));noise.build_mipmaps();noise.use(4)
vert='''#version 430
uniform mat4 M;uniform float T;in vec3 point;in float type;out vec3 p;flat out int m;
void main(){p=point;m=int(type);if(m==14 && p.z>1.45 && p.x<22.97 && p.x>22.){float f=pow(clamp((4.64-p.z)/3.,0.,1.),2.);p.x+=f*(.24*sin(T*3.25+p.y*2.1+p.z)-.22);p.y+=.095*f*cos(3*T+p.z*3.);p.z+=f*.098*(1.+cos(T*3.3+p.y*4.));} gl_Position=M*vec4(p,1.);}'''
shad=ctx.program(vertex_shader=vert,fragment_shader='#version 430\nvoid main(){}')
main=ctx.program(vertex_shader=vert,fragment_shader=Path('scripts/surface.glsl').read_text('utf-8-sig'))
quad='''#version 430
out vec2 uv;void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,0.,1.);}'''
post=ctx.program(vertex_shader=quad,fragment_shader=Path('scripts/print.glsl').read_text('utf-8-sig'));screen=ctx.vertex_array(post,[])
ambient=ctx.program(vertex_shader=quad,fragment_shader=Path('scripts/ambient.glsl').read_text('utf-8-sig'));occ=ctx.vertex_array(ambient,[]);ambient['src'].value=2;post['occlusion'].value=6
V=[];I=[];start=0
with open('surface.bin','rb') as f:
 while len(header:=np.fromfile(f,'i',3)):
  m,n,k=header;v=np.fromfile(f,'f',n*3).reshape(-1,3);idx=np.fromfile(f,'i',k*3).reshape(-1,3);V.append(np.c_[v,np.full(len(v),m,'f')]);I.append(idx+start);start+=n
buf=ctx.buffer(np.concatenate(V));ib=ctx.buffer(np.concatenate(I));print('triangles',ib.size//12,flush=True)
va,sva=[ctx.vertex_array(prog,[(buf,'3f f','point','type')],ib) for prog in [main,shad]]
def matrix(P,k,M):P[k].write(M.T.astype('f').copy().tobytes())
def unit(v):return np.array(v)/np.linalg.norm(v)
def view(eye,f,u):
 r=unit(np.cross(f,u));M=np.eye(4);M[:3,:3]=[r,np.cross(r,f),-f];M[:3,3]=-M[:3,:3]@eye;return M
sun=unit([.86,.63,.355]);main['sun'].value=tuple(sun);main['base'].write(pal.astype('f').tobytes());main['rand'].value=4;main['ref'].value=3
ctx.enable(gl.DEPTH_TEST)
shadows=[]
for i,(center,scale,res) in enumerate([([0,4,3],45,8192),([15,61,3],38,8192)]):
 V=view(np.array(center)+sun*200,-sun,[0,0,1]);P=np.diag([1/scale,1/scale,-.005,1]);P[2,3]=-1;M=P@V;matrix(shad,'M',M);matrix(main,'S'+str(i),M);dep=ctx.depth_texture((res,res));fb=ctx.framebuffer(depth_attachment=dep);fb.use();fb.clear();sva.render();dep.repeat_x=dep.repeat_y=False;dep.use(i);main['sh'+str(i)].value=i;shadows.append((dep,fb));ambient['sh'+str(i)].value=i;matrix(ambient,'S'+str(i),M)
def target(d):
 wh=(W//d,H//d);col=ctx.texture(wh,4,dtype='f4' if d==1 else 'f2');col.repeat_x=col.repeat_y=False;z=ctx.depth_renderbuffer(wh);return ctx.framebuffer([col],z),col
af,at=target(2);at.use(6);fb,tex=target(1);rf,ref=target(2);output=ctx.simple_framebuffer((W,H),components=4);tex.use(2);post['src'].value=2;post['lut'].value=5;post['grain'].value=4
P=np.zeros((4,4));P[0,0]=64/36;P[1,1]=64/36*16/9;P[2,2]=-1.0001;P[2,3]=-.0700035;P[3,2]=-1
if variant:
 from scipy.interpolate import CubicSpline
 # Time in original 24fps Blender frame units, hold from 29.5 seconds.
 trajectory=CubicSpline(np.arange(709),poses[:709],axis=0,bc_type=('not-a-knot',(1,np.zeros(6))))
 Path('playback').mkdir(exist_ok=True)
if full:
 dest='playback/'+variant+'.mp4' if variant else 'renders/silent.mp4'
 audio=['-i','圆明园·九州清晏.mp4','-map','0:v','-map','1:a:0','-c:a','copy'] if variant else []
 if variant and not Path(audio[1]).is_file():
  audio=['-i','audio/ambient.wav','-map','0:v','-map','1:a:0','-c:a','aac','-b:a','256k']
 video=f'ffmpeg -y -loglevel error -f rawvideo -pixel_format rgba -video_size {W}x{H} -framerate {fps} -i -'.split()
 preset='veryfast' if variant else 'fast'
 crf=16 if variant else 14
 encode=f'-vf vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset {preset} -crf {crf} -threads 12 -g {2*fps} -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart'.split()
 pipe=sp.Popen(video+audio+encode+[dest],stdin=sp.PIPE)
t0=time.time();frames=range(1,30*fps+1) if full else [1,143,206,254,280,325,366,400,429,466,512,542,561,586,628,716]
S=int(os.getenv('AA','8' if full or '--4k' in sys.argv else '1'))
acc=ctx.texture((W,H),4,dtype='f2');ab=ctx.framebuffer([acc]);acc.use(7)
resolve=ctx.program(vertex_shader=quad,fragment_shader="#version 430\nin vec2 uv;out vec4 color;uniform sampler2D total;uniform float cnt;void main(){color=vec4(texture(total,uv).rgb/cnt,1.);}")
resolve['total'].value=7;resolve['cnt'].value=S;done=ctx.vertex_array(resolve,[])
ctx.blend_func=gl.ONE,gl.ONE
if 'STILLS' in os.environ:frames=list(map(int,os.environ['STILLS'].split(',')))
for num,j in enumerate(frames):
 ab.use();ab.clear()
 t24=(j-1)*24/fps
 samples=S
 if variant:
  # More shutter samples on fast pans and near-field passes.
  if 17.1<=t24/24<=18.6 or 21.4<=t24/24<=25.42: samples=2*S
  shutter=.56 if fps==60 else .52
  offsets=(np.arange(samples)+.5)/samples-.5
  times=np.clip(t24+offsets*(24/fps)*shutter,0,708)
  if t24>=708:times[:]=708
  camera=trajectory(times)
  resolve['cnt'].value=samples
 for sample in range(samples):
  u=(sample+.5)/samples-.5
  if variant:
   frame=times[sample];x,y,z,A,B,F=camera[sample]
  else:
   frame=min(719.,max(0.,j-1+u*.26));i=int(frame)
   x,y,z,A,B,F=(1-(frame-i))*poses[i]+(frame-i)*poses[min(i+1,719)]
  P[0,2]=2*u/W;P[1,2]=2*((((sample*(3 if samples<7 else 5))+samples//2)%samples+.5)/samples-.5)/H
  A,B=np.radians([A,B]);T=min(29.5,frame/24);eye=np.array([x,y,z]);f=np.array([np.sin(A)*np.cos(B),np.cos(A)*np.cos(B),np.sin(B)]);M=P@view(eye,f,[0,0,1]);R=np.diag([1.,1.,-1.,1.]);main['T'].value=T
  ctx.enable(gl.DEPTH_TEST)
  if t24<=209 or t24>=574:
   rf.use();rf.clear(1.82,1.77,1.51,0.);matrix(main,'M',M@R);main['eye'].value=(x,y,-z);main['reflecting'].value=1;tex.use(3);va.render()
  fb.use();fb.clear();matrix(main,'M',M);main['eye'].value=tuple(eye);main['reflecting'].value=0;ref.use(3);va.render()
  ctx.disable(gl.DEPTH_TEST);af.use();ambient['eye'].value=tuple(eye);ambient['sun'].value=tuple(sun);matrix(ambient,'inv',np.linalg.inv(M));occ.render(vertices=3);ab.use();ctx.enable(gl.BLEND);post['T'].value=T;post['focus'].value=F;post['eye'].value=tuple(eye);post['sun'].value=tuple(sun);matrix(post,'inv',np.linalg.inv(M));screen.render(vertices=3);ctx.disable(gl.BLEND)
 output.use();done.render(vertices=3);raw=output.read(components=4)
 if full:pipe.stdin.write(raw)
 if not variant and (not full or j in [1,91,178,257,331,405,493,533,557,566,605,671,720]):Image.frombytes('RGBA',(W,H),raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB').save('renders/%04d.jpg'%j,quality=98)
 if num%fps==0 or not full:print(j,round(time.time()-t0,2),flush=True)
if full:pipe.stdin.close();assert pipe.wait()==0

