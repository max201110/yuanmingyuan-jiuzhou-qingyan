import bpy,os,sys,math,random,json
from math import sin,cos,pi,sqrt,radians
from pathlib import Path
import numpy as np
from mathutils.bvhtree import BVHTree
os.chdir(Path(__file__).resolve().parents[1]); fine='--finish' in sys.argv
if fine:bpy.ops.wm.open_mainfile(filepath=os.path.abspath('axis.blend'))
else:bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100;s.render.fps=24;s.frame_end=720;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
bpy.context.preferences.filepaths.save_version=0
path=np.load('path.npy')
if not fine:
 c=bpy.data.cameras.new('32mm • Super 35 equivalent framing'); c.lens=32;c.sensor_width=36;c.clip_start=.035;c.clip_end=700
 cam=bpy.data.objects.new('South to North',c);s.collection.objects.link(cam);s.camera=cam
 for i,(x,y,z,yaw,p,focus) in enumerate(path,1):
  cam.location=x,y,z;cam.rotation_euler=radians(90+p),0,-radians(yaw);c.dof.focus_distance=focus
  for item,key in [(cam,'location'),(cam,'rotation_euler'),(c.dof,'focus_distance')]:item.keyframe_insert(data_path=key,frame=i)
 for f,n in [(1,'前湖'),(193,'入殿'),(433,'东廊'),(625,'后湖')]:s.timeline_markers.new(n,frame=f)
else:
 s.camera.data.dof.use_dof=True;s.camera.data.dof.aperture_fstop=3.2
s.frame_set(1)
colors=['99a7a2','36454a','a1412e','612b19','2b3b40','50605a','bd9048','e8d9af','597f7f','464d37','263e29','5b594c','246057','92663d','ede2bc','696244','b7c8b9','1b1713','87725c','1f3128','cbbea3','835132','617345','374641','5c3425']
names='玉石 青砖 朱漆 楠木 筒瓦 脊饰 鎏金 窗纸 湖水 驳岸 松针 湖石 青绿彩画 琥珀 绢 罗铜 青瓷 墨影 树皮 松阴 石灰墙 清漆 嫩叶 水迹 茶汤'.split()
from collections import defaultdict
buf=defaultdict(lambda:[[],[]]); group='00'
def mesh(m,v,f):
 a,b=buf[group,m];l=len(a);a.extend(v);b.extend([tuple(l+j for j in face) for face in f])
def flush():
 for (g,m),(v,f) in buf.items():
  col=bpy.data.collections.get(g)
  if not col: col=bpy.data.collections.new(g);s.collection.children.link(col)
  data=bpy.data.meshes.new(names[m]);data.from_pydata(v,[],f);data.update();ob=bpy.data.objects.new(g+' '+names[m],data);col.objects.link(ob);ob['id']=m
  mat=bpy.data.materials.get(names[m]) or bpy.data.materials.new(names[m]);data.materials.append(mat);mat.diffuse_color=(.52,.53,.51,1)
 buf.clear()
F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(m,x,y,z,w,d,h,a=0):
 C=cos(a);S=sin(a);mesh(m,[(x+i*w*C/2-j*d*S/2,y+i*w*S/2+j*d*C/2,z+k*h/2) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],F)
def pole(m,x,y,z,r,h,n=16,r2=None):
 mesh(m,[(x+R*cos(i*2*pi/n),y+R*sin(i*2*pi/n),Z) for R,Z in [(r,z),(r2 or r,z+h)] for i in range(n)], [tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def grid(m,v,n):mesh(m,v,[(i,i+1,i+n+1,i+n) for i in range(len(v)-n) if (i+1)%n])
def roof(x,y,z,W,D,H,rot=False,roll=False,small=False,solid=False):
 w=W/2;d=D/2;R=w-.48*d
 def pt(u,v,h):return (x-v,y+u,z+h) if rot else (x+u,y+v,z+h)
 def elev(t):return H*(max(0,1-t)**1.55*.79+(1-t)*.21) if not roll else H*max(0,1-(sqrt(t*t+.012)-.10954)/.89644)**1.6
 def flat(u,t):return elev(t)+.19*H*t*t*max(0,(abs(u)-w+.86*d)/(.86*d))**2.6
 def edge(t):return R+(w-R)*max(0,(t-.54)/.46)**1.35
 def tile(u,t,k=1):return pt(u,k*d*t,flat(u,t))
 for k in [-1,1]:
  if not fine or solid:
   grid(4,[tile((i/16-1)*edge(j/20),j/20,k) for j in range(21) for i in range(33)],33)
   grid(4,[tile(k*edge(j/20),(i/10-1)*j/20)[:2]+(z+flat(edge(j/20),j/20),) for j in range(11,21) for i in range(21)],21)
   
   grid(3,[pt(k*R,j*d/20,elev(abs(j)/20) if i else elev(.55)-.04) for i in range(2) for j in range(-11,12)],23)
   for j in range(32):
    u=w*(j/16-1);a1=tile(u,1,k);a2=tile(u+w/16,1,k);mesh(2,[a1,a2,(*a2[:2],a2[2]-.23),(*a1[:2],a1[2]-.23)],[(0,1,2,3)])
  if fine:trim(k,w,d,H,R,small,roll,pt,flat,edge,tile)
 if (not fine or solid) and not roll:box(5,x,y,z+H+.12,2*R+.3,.31,.3,pi/2 if rot else 0)
 if not fine or solid:box(3,x,y,z-.24,W-1.7,D-1.7,.32,pi/2 if rot else 0)
def panel(x,y,z,w,h,rot=False,a=0):
 a+=pi/2 if rot else 0
 def part(m,u,v,Z,W,D,H):box(m,x+u*cos(a)-v*sin(a),y+v*cos(a)+u*sin(a),z+Z,W,D,H,a)
 if not fine:
  part(3,0,0,h*.15,w,.115,h*.3);part(7,0,0,h*.65,w,.036,h*.7)
  for i in [-1,1]:part(2,i*(w/2-.04),0,h/2,.08,.13,h)
  for t in [.30,.34,.93,1]:part(2,0,0,h*t,w,.125,.082)
 else:carve(part,w,h)
def hall(label,Y,N,b,h):
 global group
 group=label;w=N*b;z=1.64;H=h+z
 if not fine:
  box(0,0,Y,1.3,w+5.8,15.6,.68);box(0,0,Y,1.54,w+6,15.8,.16)
  for k in [-1,1]:
   for j in range(5):box(0,0,Y+k*(7.91+.175+j*.35),1.31-j*.064,6.9,.36,.64-j*.128)
   box(20,k*w/2,Y,z+h/2,.4,9.7,h)
   for i in range(N+1):
    x=i*b-w/2
    if not fine:pole(2,x,Y+k*6.35,z,.255,h,32,.225)
    if i<N:
     if i==N//2:
      for side in [-1,1]:
       for j in range(2):panel(side*(b/2-.21-.15*j),Y+k*4.05,z,b/4,3.94,True)
     else:
      for j in range(4):panel(x+(j+.5)*b/4,Y+k*4.6,z,b/4,3.94)
   box(2,0,Y+k*4.6,z+(3.98+h)/2,w,.32,h-3.98)
   box(12,0,Y+k*6.35,H-.39,w+.7,.48,.68)
 else:halltrim(Y,N,b,h)
 roof(0,Y,H+.65,w+5.5,16.8,3.85,roll=Y>1)
def wing(k,Y):
 global group
 group=('东' if k>0 else '西')+'配殿'+str(Y)
 if not fine:
  box(0,k*26,Y,1,8.7,15,.59);box(20,k*30,Y,3.31,.25,14,4.12)
  for l in [-1,1]:box(20,k*26,Y+l*7,3.31,8,.25,4.12)
  box(2,k*22,Y,4.95,.3,14,.65)
 for i in range(4):
  for j in range(4):
   yy=Y-7+3.5*i+(j+.5)*.875
   if Y==56.5 and i in [1,2]:
    if i==1 and j==1:panel(22*k,yy+.28,1.3,.875,3.36,True,-k*.77)
    elif i==2 and j==2:panel(22*k,yy-.24,1.3,.875,3.36,True,k*.77)
    elif (i,j) in [(1,0),(2,3)]:panel(22*k,yy,1.3,.875,3.36,True)
   else:panel(22*k,yy,1.3,.875,3.36,True)
 roof(k*26,Y,5.76,17.6,10.1,2.19,True,True,True)
def corridor(k):
 global group
 group=('东' if k>0 else '西')+'廊'
 if not fine:
  box(0,k*20,38,1,4.34,84,.39)
  for i in range(25):
   for x in [18.36,21.64]:pole(2,k*x,-4+i*3.5,1.19,.155,3.55,24,.142)
  for x in [18.36,21.64]:box(12,k*x,38,4.52,.28,84,.42)
  for j in range(4):box(0,k*17.7,20,1.018-j*.025,1.05,4.5,.34-j*.05)
  for y,w in [(0,10.8),(38,14),(69,14)]:
   L=19-w;xx=k*(w+L/2)
   box(0,xx,y,1,L,4,.4);box(3,xx,y,4.5,L,4.2,.4)
   for side in [-1,1]:
    for i in range(3):pole(2,k*(w+i*L/3),y+side*1.67,1.19,.17,3.4)
 else:coltrim(k)
 for y,w in [(0,10.8),(38,14),(69,14)]:roof(k*(w+19)/2,y,4.8,21-w,4.8,1.17,False,True,True)
 roof(k*20,38,4.9,86,5.25,1.22,True,True,True)
islands=[(-115,99,41,31),(-104,160,44,32),(-69,214,44,31),(-9,242,36,33),(55,240,35,28),(113,209,37,31),(148,155,33,31),(131,100,42,28)]
if not fine:
 box(8,0,75,-.1,750,720,.2);box(9,0,33,.29,128,114,1.25);box(1,0,32,.93,73,111,.12)
 for y in [-24,90]:box(0,0,y,.42,97,.78,1.03)
 for k in [-1,1]:
  box(0,k*21,-23,1.02,42,.47,.24);box(0,k*21,-23,1.78,42,.15,.17)
  for j in range(28):pole(0,k*(.75+j*1.5),-23,1.10,.113,.89,8)
 for x,y,w,d in islands:
  grid(9,[(x+w*cos(i*pi/32)*r,y+d*sin(i*pi/32)*r,h+.15*sin(i*.7)) for r,h in [(1.06,-.3),(.93,.7),(.65,2),(.01,3.5)] for i in range(65)],65)
if fine:exec(Path('scripts/detail.py').read_text('utf-8-sig'))
for label,y,n,b,h in [('01 圆明园殿',0,5,4.2,5.4),('02 奉三无私殿',38,7,3.8,5.25),('03 九州清晏殿',69,7,3.8,5.75)]:hall(label,y,n,b,h)
if not fine:box(20,0,76,4.27,11.4,6.8,5.2)
roof(0,76,7.1,14,10,2.5,False,True)
for k in [-1,1]:
 corridor(k)
 for y in [16,56.5]:wing(k,y)
flush()
if fine:finish();flush()
# Verify actual animated poses, sweep and clearances.
poses=[]
for j in range(1,721):
 s.frame_set(j);cam=s.camera;poses.append([*cam.location,-math.degrees(cam.rotation_euler.z),math.degrees(cam.rotation_euler.x)-90,cam.data.dof.focus_distance])
assert np.max(np.abs(np.array(poses)-path))<.0001
s.frame_set(1)
geo=[o for o in s.objects if o.type=='MESH']; clearance=np.full(720,1000.); hits=[]
with open('surface.bin' if fine else 'gray.bin','wb') as file:
 for o in geo:
  a=o.data;v=np.empty(len(a.vertices)*3,'f');a.vertices.foreach_get('co',v);v=v.reshape(-1,3);a.calc_loop_triangles();tri=np.empty(len(a.loop_triangles)*3,'i');a.loop_triangles.foreach_get('vertices',tri);tri=tri.reshape(-1,3)
  if not len(tri):continue
  t=BVHTree.FromPolygons(v,tri,all_triangles=True)
  for i,p in enumerate(path[:,:3]):
   near=t.find_nearest(p,2.)[-1];clearance[i]=min(clearance[i],near if near!=None else 1000)
   if i and np.linalg.norm(p-path[i-1,:3])>.00001:
    off=p-path[i-1,:3]
    if t.ray_cast(path[i-1,:3],off,float(np.linalg.norm(off)))[0]!=None:hits.append((o.name,i))
  np.array([o['id'],len(v),len(tri)],'i').tofile(file);v.tofile(file);tri.tofile(file)
print('clearance',min(clearance),np.argmin(clearance)+1,'hits',hits[:10]);assert not hits and min(clearance)>.25
np.savetxt('preview/'+('final' if fine else 'block')+'-audit.csv',np.c_[np.arange(1,721),poses,clearance],delimiter=',',fmt='%.6f',header='frame,x,y,z,heading,pitch,focus,clearance')
Path('palette.json').write_text(json.dumps(colors));np.save('cam.npy',poses)
if fine:shade()
else:
 s.render.engine='BLENDER_WORKBENCH';s.display.shading.light='STUDIO';s.display.shading.show_cavity=True;s.display.shading.show_shadows=True;s.display.render_aa='FXAA';s.render.resolution_percentage=25
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA'
s.render.filepath="//renders/frames/" if fine else "//preview/"
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('palace.blend' if fine else 'axis.blend'),compress=True)
if not fine:
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93
 for i in range(1,721):
  s.frame_set(i);s.render.filepath=os.path.abspath('preview/%04d.jpg'%i);bpy.ops.render.render(write_still=True)




