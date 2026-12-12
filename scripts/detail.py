random.seed(281);U=random.uniform;pick=random.choice
from mathutils import Vector

def rod(m,a,b,r,r2=None,n=7):
 a=Vector(a);b=Vector(b);u=(b-a).normalized();v=u.orthogonal().normalized();w=u.cross(v);mesh(m,[tuple(p+(v*cos(i*2*pi/n)+w*sin(i*2*pi/n))*R) for p,R in [(a,r),(b,r2 or r)] for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,i+n) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))])
def oval(m,x,y,z,w,d,h,n=10,jit=0):
 v=[]
 for j in range(7):
  a=(j/6-.5)*pi
  for i in range(n+1):
   t=i*2*pi/n;f=cos(a)*U(1-jit,1+jit);v.append((x+w*cos(t)*f,y+d*sin(t)*f,z+h*(sin(a)+U(-jit,jit))))
 grid(m,v,n+1)
def trim(k,w,d,H,R,small,roll,pt,flat,edge,tile):
 def up(p,e):return (*p[:2],p[2]+e)
 step=.234 if small else .206
 for j in range(-int(w/step),int(w/step)+1):
  u=j*step;start=0 if abs(u)<=R else .54+.46*((abs(u)-R)/(w-R))**(1/1.35)
  if start>=.995:continue
  grid(5,[up(tile(u+.068*cos(a*pi/4),start+(1-start)*b/13,k),.009+.074*sin(a*pi/4)) for b in range(14) for a in range(5)],5)
  p=tile(u,1,k);q=tile(u,.985,k);rod(5,up(q,-.01),up(p,-.01),.093,n=9)
  if not small:
   c0=Vector(p);out=Vector(tile(u,1.002,k))-c0;out.normalize();out.z=0;out.normalize();side=Vector((-out.y,out.x,0));upv=Vector((0,0,1))
   for radius,delta,mat in [(.091,.014,5),(.073,.016,4),(.057,.019,5),(.025,.023,6)]:rod(mat,c0+out*(delta-.008),c0+out*delta,radius,n=16)
   for i0 in range(7):
    off=side*cos(i0*2*pi/7)+upv*sin(i0*2*pi/7);rod(5,c0+out*.019+off*.032,c0+out*.024+off*.032,.012,n=5)
   c0+=side*.102-upv*.046
   mesh(5,[tuple(c0+side*x0+upv*z0+out*y0) for y0 in [-.044,.011] for x0,z0 in [(-.092,.014),(.092,.014),(.057,-.07),(0,-.12),(-.057,-.07)]],[(0,1,2,3,4),(5,6,7,8,9)]+[(a,(a+1)%5,5+(a+1)%5,5+a) for a in range(5)])
   for line in range(1,13):
    t=start+(1-start)*line/13
    grid(5,[up(tile(u+.071*cos(a*pi/6),t+v,k),.011+.078*sin(a*pi/6)) for v in [-.0025,.0025] for a in range(7)],7)
 for j in range(18):
  a=.54+.46*j/18;b=.54+.46*(j+1)/18
  for side in [-1,1]:rod(5,up(tile(k*edge(a),a,side),.08),up(tile(k*edge(b),b,side),.08),.115)
 for side in [-1,1]:
  for j in range(10):
   a=.54*j/10;b=.54*(j+1)/10;rod(5,up(tile(R*k,a,side),.052),up(tile(R*k,b,side),.052),.092)
  if not small:
   for j in range(5):
    t=.942-.046*j;x,y,z=tile(k*edge(t),t,side);z+=.19
    oval(5,x,y,z,.1,.145,.118,7);oval(5,x+.06*k,y+.068*side,z+.124,.069,.064,.091,7);rod(5,(x-.06*k,y,z),(x-.115*k,y-.13*side,z+.155),.051,.017)
 if not roll:
  for j in range(9):
   x,y,z=pt(k*(R-.09+.057*j),0,H+.27+.01*j*j);oval(5,x,y,z,.32-.026*j,.21-.012*j,.15,9)
 if not small:
  for i in range(-int((w-.85)/.248),int((w-.85)/.248)+1):
   u=i*.248;rod(2,up(tile(u,.78,k),-.37),up(tile(u,.99,k),-.25),.07,n=8)
   rod(12,up(tile(u,.99,k),-.25),up(tile(u,.993,k),-.25),.069)
  # suspended eave chimes
  for j in [-1,1]:
   x,y,z=tile(w*j*.985,.986,k);pole(15,x,y,z-.69,.013,.67);pole(15,x,y,z-.74,.112,.18,12,.047);rod(15,(x,y,z-.74),(x,y,z-.97),.009);oval(15,x,y,z-1,.04,.018,.078)
def carve(P,w,h):
 for side in [-1,1]:
  for z in [.045,.264,.317,.347,.922]:P(3,0,side*.067,h*z,w-.067,.033,.031)
  for k in [-1,1]:
   P(3,k*(w/2-.094),side*.068,h*.153,.024,.026,h*.227)
   for z in [.062,.244]:
    for r in [0,1,2]:
     P(13,k*(w/2-.159-.034*r),side*.078,h*z,.016,.011,.092-.016*r)
     P(13,k*(w/2-.187),side*.078,h*z+(.033-.032*r),.093,.012,.014)
  for z in [.318,.342]:P(15,w*.353,side*.09,h*z,.077,.016,.029)
  P(13,w*.353,side*.09,h*.33,.036,.022,.118)
  P(6,w*.353,side*.121,h*.33,.018,.048,.074)
 for j in range(1,6):P(3,(j/6-.5)*w,0,h*.637,.024,.081,h*.59)
 for j in range(1,13):
  z=h*(.34+.59*j/13);P(3,0,0,z,w,.082,.021)
  if j in [2,6,10]:
   for i in [-2,0,2]:
    for l in [-1,1]:P(3,i*w/6+l*.047,0,z,.015,.082,.18);P(3,i*w/6,0,z+l*.085,.094,.08,.015)
 for j in [-1,1]:
  for l in [-1,1]:P(13,l*(w/2-.122),.059*j,.153*h,.031,.028,.213*h);P(13,0,.059*j,(.15+l*.105)*h,w-.21,.027,.032)
  P(6,0,.066*j,h*.322,w,.012,.012)
def foot(x,y,z,r):
 for j in range(8):
  a=pi*j/7;pole(0,x,y,z+.092+.014*j,r*(1.34+.125*sin(a)),.015,32)
 for j in range(22):
  a=pi*j/11;pole(13,x+cos(a)*r*1.107,y+sin(a)*r*1.107,z+.295,.012,.019,7)
 for e in [.244,.327,.366]:pole(13,x,y,z+e,r*1.137,.011,32)
 for s1,h,h2,m in [(1.6,0,.095,0),(1.32,.095,.11,0),(1.46,.19,.06,0),(1.11,.25,.086,15),(1.12,.34,.018,6)]:pole(m,x,y,z+h,r*s1,h2,24)
def halltrim(Y,N,b,h):
 for side in [-1,1]:
  for i in range(N):
   if i!=N//2:
    for j in range(4):panel((i-N/2)*b+(j+.5)*b/4,Y+side*4.6,1.64,b/4,3.94)
   else:
    for k in [-1,1]:
     for j in range(2):panel(k*(b/2-.21-.15*j),Y+side*4.05,1.64,b/4,3.94,True)

 w=N*b;H=h+1.64
 for side in [-1,1]:
  for i in range(N+1):
   x=i*b-w/2;y=Y+side*6.35;foot(x,y,1.64,.25)
   for j in range(4):
    box([12,2,12,5][j],x,y,H-.12+j*.18,.53+j*.38,.73+j*.29,.178)
    for k in [-1,1]:box(12,x+k*(.23+j*.18),y,H+j*.18,.19,1.06+j*.19,.18)
   box(12,x,Y,H-.27,.32,12.8,.45)
   if i==N:continue
   x+=b/2
   for Y1 in [Y+side*4.6,Y+side*6.35]:
    for j in [-1,1]:box(6,x,Y1,H-.4+j*.242,b-.14,.502,.027)
    for j in range(-6,7):
     for face in [-1,1]:
      X=x+j*.237;Y2=Y1+face*.253;Z=H-.397
      for u in [-1,1]:
       for v in [-1,1]:rod(6,(X+u*.125,Y2,Z),(X,Y2,Z+v*.176),.012,n=4)
      oval(13,X,Y2,Z,.05,.011,.073,6)
   for i1 in range(10):box(12,x-b/2+i1*b/10,y+side*.56,H+.41,.17,2.27,.31)
  # Interlocking brackets, painted tie beams and transoms
  for i in range(N*2+1):
   X=(i-N)*b/2;yy=Y+side*6.35
   for t in [-1,1]:
    for a in range(3):
     Z=H-.21+a*.151;xx=X+t*(.14+.128*a)
     box(12,xx,yy+side*(.39+.12*a),Z,.165,.32,.126)
     box(5,xx,yy+side*(.39+.12*a),Z+.069,.21,.36,.04)
     box(13,xx,yy+side*(.56+.12*a),Z,.105,.014,.042)
    for a in range(4):
     Z=H-.39+a*.168;xx=X+t*(.092+.136*a);cy=yy+side*(.43+a*.111)
     box(12,xx,cy,Z,.225,.53,.11);box(3,xx,cy,Z+.067,.162,.431,.022)
     box(5,xx,cy,Z+.091,.142,.29,.061);box(12,xx,cy+.244*side,Z+.043,.148,.092,.109)
     box(13,xx,cy+.292*side,Z+.06,.092,.014,.015)
     box(12,X,cy-.055*side,Z+.082,.30+.28*a,.176,.105)
   box(12,X,yy+.32*side,H-.455,.32,.385,.17)
   for level in range(3):
    box(12,X,yy+side*(.31+.14*level),H-.298+.16*level,.525+.23*level,.203,.067)
    box(13,X,yy+side*(.418+.14*level),H-.31+.16*level,.512+.23*level,.015,.014)
  for i in range(N):
   X=(i+.5-N/2)*b;yy=Y+side*4.81
   box(12,X,yy,5.92,b-.17,.16,.56)
   for z in [5.675,6.164]:box(13,X,yy+side*.09,z,b-.18,.024,.027)
   for j in range(-7,8):
    xx=X+j*b/16
    for t in [-1,1]:
     for k1 in [-1,1]:rod(13,(xx+t*b/32,yy+side*.093,5.924),(xx,yy+side*.093,5.924+k1*.172),.012,n=5)
    rod(6,(xx,yy+side*.088,5.924),(xx,yy+side*.108,5.924),.038,n=8)
  for q in [1.045,1.4,1.566]:box(0,0,Y+side*7.805,q,w+5.92,.18,.065)
 for i in range(19):box(3,0,Y-6+i*.67,H-.045,w,.18,.17)
 for k in [-1,1]:
  for j in range(2):pole(2,k*b/2,Y+(-1)**j*2.65,1.64,.22,h,28);foot(k*b/2,Y+(-1)**j*2.65,1.64,.22)
  for j in range(3):
   x=k*(3.7+j*2.47);box(3,x,Y,2.24,1.87,1.21,.14)
   for u in [-1,1]:
    for v in [-1,1]:box(3,x+u*.83,Y+v*.47,1.94,.095,.095,.6)
def coltrim(k):
 for i in range(25):
  y=-4+i*3.5
  for x in [18.36,21.64]:
   foot(k*x,y,1.195,.155)
   for Z in [4.38,4.64]:pole(6,k*x,y,Z,.169,.038,20)
   for j in [-1,1]:
    rod(3,(k*x,y+j*.04,3.79),(k*x,y+j*.68,4.39),.08,n=6)
    rod(3,(k*x,y+j*.03,4.02),(k*x,y+j*.98,4.37),.062,n=6)
   for j in [-1,1]:
    for a in range(5):
     d=.15+a*.112;z=4.24-.44*(1.-a/5)**2
     box(12,k*x,y+j*d,z,.168,.119,.083)
     box(13,k*x,y+j*d,z-.041,.177,.119,.019)
   for a in range(4):box(12,k*x,y,4.21+.073*a,.44+.11*a,.47+.18*a,.066)
  for side in [-1,1]:
   for i in range(-6,7):
    X=k*20+i*.22
    for dx in [-1,1]:
     for dz in [-1,1]:rod(13,(X+dx*.095,y+side*.138,4.47),(X,y+side*.138,4.47+dz*.075),.008,n=5)
    rod(6,(X,y+side*.125,4.47),(X,y+side*.151,4.47),.027,n=8)
  box(2,k*20,y,4.46,3.65,.25,.375);box(12,k*20,y,4.46,3.13,.263,.235)
  for j in [-1,1]:box(6,k*20,y,4.47+.095*j,3.11,.269,.014)
 for j in range(13):box(3,k*(18.5+j*.25),38,4.697,.087,84,.094)
 for Y in [16,56.5]:
  for side in [-1,1]:
   y=Y+side*7.145
   for i in range(4):
    x=k*(22.25+2.49*i);pole(2,x,y,1.295,.155,4.07,24);foot(x,y,1.295,.155)
   for z,m,H in [(1.6,1,.58),(1.93,0,.09),(4.73,12,.34),(4.58,13,.024),(5.04,2,.29)]:box(m,k*26,y,z,7.98,.18,H)
   for i in range(3):
    x=k*(23.5+2.49*i)
    box(3,x,y+side*.072,3.32,1.76,.084,1.91);box(7,x,y+side*.122,3.32,1.61,.023,1.77)
    for j in range(11):box(3,x+(j-5)*.16,y+side*.156,3.32,.028,.069,1.8)
    for j in range(12):box(3,x,y+side*.162,3.32+(j-5.5)*.16,1.61,.072,.025)
    for z in [2.36,4.28]:box(2,x,y+side*.166,z,1.89,.183,.088)
  for i in range(5):
   x=k*22.02;y=Y-7+3.5*i;box(12,x,y,5.23,.59,.7,.19);box(12,x,y,5.39,.84,1.15,.14)
 for i in range(24):
  y=-2.25+i*3.5
  for x in [18.36,21.64]:
   for t in [-1,1]:
    for a in range(-6,7):
     for u in [-1,1]:rod(13,(k*x+.157*t,y+.21*a,4.49+u*.088),(k*x+.157*t,y+.21*a+.106,4.49),.008,n=5)
 for y,w in [(0,10.8),(38,14),(69,14)]:
  for side in [-1,1]:
   for i in range(3):foot(k*(w+i*(19-w)/3),y+side*1.67,1.19,.17)
   box(12,k*(w+19)/2,y+1.85*side,4.33,19-w,.29,.241)
 for x in [18.36,21.64]:
  for z in [4.37,4.66]:box(6,k*x,38,z,.293,84,.016)
 for j in range(14):
  y=-4+j*6.4
  if 9<y<24 or 49<y<64:continue
  box(20,k*31,y,2.47,.36,6.5,3.4);box(4,k*31,y,4.22,.73,6.54,.22)

  # Grey brick plinth, projecting stone course, plaster piers and overlapping wall tiles.
  box(1,k*31,y,1.29,.45,6.4,.67)
  for z,w,h,m in [(1.62,.53,.092,0),(1.69,.45,.042,4),(4.04,.47,.084,0),(4.11,.58,.06,4),(4.4,.13,.14,5)]:box(m,k*31,y,z,w,6.4,h)
  for t in [-1,1]:
   for i in range(32):
    Y=y-3.1+i*.2
    rod(5,(k*31,Y,4.405),(k*31+t*.43,Y,4.24),.078,n=10)
    rod(4,(k*31+t*.424,Y,4.24),(k*31+t*.448,Y,4.24),.062,n=10)
   box(20,k*31,y+3.2*t,2.87,.46,.34,2.34)
   box(1,k*31,y+3.2*t,1.32,.58,.45,.66)
   box(0,k*31,y+3.2*t,1.65,.6,.48,.12)
   box(4,k*31,y+3.2*t,4.04,.57,.51,.12)

# Distant silhouettes. Balcony and upper gallery share the old foundation.
def upper_gallery(x,y):
 w=16.8 if x==55 else 14.4
 z=8.84;h=4.27
 box(3,x,y,8.16,w-1.8,7,1.56);box(12,x,y,z-.15,w+.76,9.4,.46)
 box(3,x,y,z,w+.93,9.55,.16);box(3,x,y,z+1.96,w-2.35,6.14,3.97)
 for sign in (-1,1):
  Y=y+4.31*sign
  for a in range(6):
   X=x+w*(a/5-.5);pole(2,X,Y,z,.20,h,12)
   for i in range(3):box(12,X,Y,z+h-.72+.21*i,.52+.37*i,.68+.3*i,.19)
  for Z in (.19,.92,1.04):box(2,x,Y,z+Z,w,.118,.088)
  for i in range(51):pole(3,x+w*(i/50-.5),Y,z+.17,.052,.77,6)
  box(12,x,Y,z+h-.56,w+.44,.42,.54);box(13,x,Y,z+h-.76,w+.53,.46,.061)
  for i in range(20):
   u=(w-2.5)/20;X=x+u*(i-9.5)
   box(7,X,y+sign*3.08,z+2.18,u-.11,.083,2.17)
   for j in range(3):box(3,X+u*(j-1)/4,y+sign*3.146,z+2.18,.037,.083,2.22)
  for j in range(7):box(3,x,y+sign*3.15,z+1.19+.329*j,w-2.46,.06,.045)
  for i in range(1,4):pole(2,x+w*.5*sign,y+2.155*(i-2),z,.19,h,12)
  box(12,x+w*.5*sign,y,z+h-.55,.4,8.6,.51)
 roof(x,y,z+h,w+3.34,12.22,3.73,False,False,True,True)

def tea():
 global group
 group='东轩 · 茶事';x=23.45;y=57.18
 box(21,x,y,2.09,.99,2.43,.087);box(3,x,y,2.013,.906,2.35,.084)
 for i in [-1,1]:
  for j in [-1,1]:
   X=x+i*.397;Y=y+j*1.075;box(21,X,Y,1.65,.084,.093,.74);box(13,X,Y,1.35,.097,.1,.114);box(21,x,Y,1.487,.795,.035,.04)
  for z in [1.57,1.928]:box(3,x+i*.396,y,z,.06,2.129,.056)
  for z in [2.115,2.06]:box(13,x+i*.494,y,z,.008,2.42,.012)
 grid(14,[(x-.32+.58*i/12,y-.41+j*.042,2.139+.055*(abs(j/14-1))**10+.003*sin(i)) for j in range(29) for i in range(13)],13)
 for j in [-1,1]:
  Y=y+.178+.594*j;rod(14,(x-.323,Y,2.19),(x+.27,Y,2.19),.051,n=32);rod(13,(x-.36,Y,2.19),(x-.319,Y,2.19),.033,n=20)
 X=x-.198;Y=y-.694
 def lathe(m,l):grid(m,[(X+r*cos(i*pi/32),Y+r*sin(i*pi/32),2.135+h) for r,h in l for i in range(65)],65)
 lathe(16,[(0,0),(.06,.002),(.12,.019),(.114,.024),(.071,.016),(.034,.017),(.034,.038),(.069,.067),(.085,.127),(.079,.126),(.071,.083),(0,.05)])
 lathe(6,[(.0853,.125),(.0856,.13),(.078,.131)]);lathe(24,[(0,.106),(.077,.106)])
 for j in range(3):rod(13,(x+.113+.041*j,Y-.16,2.147),(x+.13+j*.053,Y+.157,2.147),.012,n=12)
 # Shaped apron, corner braces, beaded edge and bronze foot sleeves.
 for i in [-1,1]:
  for j in [-1,1]:
   xx=x+.40*i; yy=y+1.076*j
   for l in range(12):
    a=l/12;b=(l+1)/12
    rod(21,(xx,yy-j*.31*a,1.74+.154*a**.36),(xx,yy-j*.31*b,1.74+.154*b**.36),.021,n=10)
   for z in [1.423,1.775,1.857]:box(21,xx,yy,z,.097,.101,.018)
  for z in [1.9,1.959,2.044,2.123]:rod(21,(x+i*(.494 if z>2 else .43),y-1.135,z),(x+i*(.494 if z>2 else .43),y+1.135,z),.009,n=12)
 # Give the scroll silk edging and raised spindle collars
 for j in [-1,1]:
  rod(13,(x-.368,y+.178+.594*j,2.19),(x-.358,y+.178+.594*j,2.19),.038,n=32)
  for k in [-1,1]:rod(13,(x-.03+.264*k,y+.178+.594*j,2.19),(x-.03+.264*k+.007,y+.178+.594*j,2.19),.0515,n=32)
 for (g,m),(verts,faces) in buf.items():
  if g==group:verts[:]=[(xx,yy,zz-.178*min(1,max(0,(zz-1.295)/.6))) for xx,yy,zz in verts]
 for j in [-1,1]:
  grid(14,[(22.52+.067*cos(i*.3325)+.016*sin(i*.62)+.17*(q/28)**3,56.5+j*(1.43+.01075*i+.23*sin(q*.144)-.34*(q/28)**4),4.65-.107*q+.062*sin(i*.05)*(q/28)**3) for q in range(29) for i in range(181)],181)
 for X in [24.8,26.7,28.5]:
  box(3,X,56.5,1.37,.13,13.8,.11);pole(2,X,59.35,1.29,.143,3.8)
 for j in range(6):panel(29.5,54.2+j,1.38,1.,3.15,True)
 for j in range(9):
  X=U(20.36,21.45);Y=U(53.1,54.95);r=U(.048,.373)
  mesh(23,[(X+r*cos(i*pi/21)*U(.78,1.12),Y+r*1.47*sin(i*pi/21)*U(.8,1.18),1.197+j*.0001) for i in range(42)],[tuple(range(42))])
def pine(X,Y,Z,H,near=True):
 P=Vector((X,Y,Z));a=U(0,6);u=Vector((cos(a),sin(a),0));p=P
 for i in range(1,10):
  q=P+u*(H*.134*sin(i*.67))+Vector((H*.013*sin(i*3.8),0,H*i/9))
  if near or Y<0:
   if i==1:
    rings=[]
    for step in range(109):
     b1=step/12;cen=P+u*(H*.134*sin(.67*b1))+Vector((H*.013*sin(b1*3.8),0,H*b1/9))
     for idx in range(37):
      aa=idx*pi/18;rad=H*(.036-.00357*b1+.023*math.exp(-b1*3))*(1+.058*cos(aa*7+b1*2)+.034*sin(aa*11+b1)+.065*sin(3*aa-2.75*b1))
      rings.append(tuple(cen+Vector((cos(aa),sin(aa),0))*rad))
    grid(18,rings,37)
  else:rod(18,p,q,H*(.037-.00365*i),H*(.0335-.00355*i),10)
  p=q
  if i<3:continue
  for j in range(2 if near else 1):
   A=a+i*2.43+j*2.86;d=Vector((cos(A),sin(A),0));L=U(.78,1.16)*H*(.481-.039*i);b=q+d*L*.58+Vector((0,0,L*.046));r=q+L*d+Vector((0,0,U(.12,.42)*L));rod(18,q,b,L*.06,L*.032);rod(18,b,r,L*.033,L*.009)
   for l in range(5 if near else 3):
    J=U(0,6.28);e=r+Vector((cos(J)*.083,sin(J)*.083,U(-.013,.052)))*H;rod(18,b,e,H*.005,.018,5)
    state=random.getstate()
    if near or (Y<0 and abs(X)<35):
     for stem in range(27 if near else 13):
      A1=U(0,2*pi);rr=H*U(.007,.115);head=e+Vector((rr*cos(A1),rr*sin(A1),U(-.013,.025)*H+.22*rr));end=head+Vector((.055*cos(A1),.055*sin(A1),.057))*H*.59
      rod(18,e,head,H*.0017,H*.0009,4)
      for _ in range(12):
       a1=U(0,2*pi);o=head.lerp(end,U(.01,.91));le=H*U(.012,.047);tip=o+Vector((cos(a1),sin(a1),U(.11,.94)))*le
       off=Vector((-sin(a1),cos(a1),0))*le*.105
       mesh(pick([10,19,19,22]),[tuple(o),tuple(o.lerp(tip,.43)+off),tuple(tip),tuple(o.lerp(tip,.43)-off)],[(0,1,2,3)])
    random.setstate(state)
    dense=near or (Y<0 and abs(X)<35)
    oval(pick([10,19,19]),*e,H*(.039 if dense else .095),H*(.041 if dense else .092),H*(.013 if dense else .035),8,.36)
    if near:
     for f in range(27):
      B=U(0,6.28);T=e+H*Vector((cos(B)*U(.01,.11),sin(B)*U(.01,.11),U(-.03,.038)))
      m=pick([10,10,19,22]);mesh(m,[tuple(T+H*Vector((cos(k*2.4)*U(.003,.013),sin(k*2.4)*U(.003,.013),U(-.015,.036)))) for k in range(8)],[(0,1,2),(3,4,5),(0,6,7)])
def rock(X,Y,S):
 # porous limestone from warped rings
 state=random.getstate()
 for k in range(461):
  a=U(0,2*pi);rr=U(.51,1.31);cx=X+S*rr*cos(a);cy=Y+S*rr*sin(a)*.665;h=U(.095,.54)*S*(1.67-rr)
  for j in range(7):
   b=U(0,6.29);l=h*U(.32,1.21);dx=cos(b);dy=sin(b)
   mesh(pick([10,19,22,10]),[(cx,cy,.978),(cx+.23*l*dx-.018*dy,cy+.23*l*dy+.018*dx,.98+.61*l),(cx+.72*l*dx,cy+.72*l*dy,.98+l*.83),(cx+.23*l*dx+.018*dy,cy+.23*l*dy-.018*dx,.98+.61*l)],[(0,1,2,3)])
 random.setstate(state)
 for i in range(7):
  x=X+U(-.5,.5)*S;y=Y+U(-.28,.28)*S;z=1+S*(.25+i*.185);a=U(-.8,.8);v=[]
  state0=random.getstate()
  for j in range(97):
   t=j*pi/48;R=.37+.105*sin(3*t+i);D=.155+.042*cos(5*t)
   for l in range(33):
    b=pi*l/16;f=(R+D*cos(b)+.035*sin(t*9+b*3)+.015*sin(19*t+8*b)+U(-.006,.006))*S;v.append((x+f*cos(t)*cos(a)-S*.18*sin(b)*sin(a),y+f*cos(t)*sin(a)+S*.18*sin(b)*cos(a),z+f*1.27*sin(t)))
  random.setstate(state0)
  for rep in range(275):random.random()
  grid(11,v,33);oval(11,X,Y,1+.54*S,.37*S,.31*S,.64*S,11,.22)
def finish():
 global group
 tea();group='庭园 · 松石'
 for x,y,h in [(-15,-13,11),(16,-15,10),(-12,18,10.6),(9.9,25.5,9.2),(14,10.4,7.4),(-13,49,12),(13.2,49,8),(13,59,8),(26,82,12),(11,84,9),(35,85,7),(-18,84,11),(31,-17,8),(-30,-12,14)]:pine(x,y,1,h)
 for x,y,r in [(-12,16,1.6),(10.2,24,1.15),(12,24.6,.68),(14,11,1.1),(14,81,1.4),(25,84,1.51)]:rock(x,y,r)
 for side in [-1,1]:
  for Y in [-11,27,58]:
   X=side*5.92
   for z,r,h,r2,m in [(0,.75,.28,.68,0),(.28,.48,.66,.74,15),(.94,.74,.36,.63,15),(1.29,.66,.055,.66,13),(1.346,.6,.005,.6,17)]:pole(m,X,Y,.99+z,r,h,28,r2)
   for l in [-1,1]:oval(13,X+l*.704,Y,2.03,.132,.126,.144)
 pole(0,-7.5,13,.99,.55,1.26,8,.34);rod(0,(-7.5,13,2.19),(-7.5,13.11,2.35),.634,n=24);rod(15,(-7.5,12.8,1.89),(-7.5,13.49,2.928),.028)
 for side in [-1,1]:
  for i in range(28):
   x=side*(.75+i*1.5);oval(0,x,-23,2.045,.135,.136,.161)
   if i<27:
    box(0,x+.75*side,-23,1.4,1.3,.115,.45);box(0,x+.75*side,-23,1.64,1.33,.175,.07)
  for j in range(22):
   x=side*U(20,65);y=U(-24,-20);pine(x,y,.68,U(5,15),False)
 # ravine shores, distant gardens & layered mountains
 flush();group='后湖 · 八岛与远山'
 for x,y,w,d in islands:
  for i in range(33):
   a=U(0,6.283);r=U(.48,.92);X=x+cos(a)*w*r;Y=y+sin(a)*d*r;H=U(4.7,15)
   if x in [-9,55,113] and Y<y and abs(X-x-(23-x)*(y-Y)/(y-96))<12:H*=.25
   pine(X,Y,.94,H,False)
  box(20,x,y,5.1,15,8,4.42);roof(x,y,7.3,22.6 if x in [-9,55] else 19,14 if x in [-9,55] else 12,2.1 if x in [-9,55] else 3.2,False,True,True,True)
  if x in [-9,55]:upper_gallery(x,y)
  box(0,x,y,2.72,18,10.8,.68)
  for side in [-1,1]:
   box(12,x,y+side*4.86,6.71,16.9,.52,.54)
   for i in range(-3,4):
    pole(2,x+i*2.6,y+side*4.86,3,.21,4.4)
    box(12,x+i*2.6,y+side*4.86,7.04,1.23,1.43,.23)
   for i in range(-7,8):
    box(3,x+i,y+side*4.071,3.68,.99,.141,1.24)
    for j in range(4):box(3,x+i-.5+.25*j,y+side*4.082,5.32,.049,.106,2.37)
   for j in range(9):box(2,x,y+side*4.07,4.22+j*.27,15.1,.11,.053)
  for i in range(60):
   a=i*pi/30;oval(9,x+w*cos(a),y+d*sin(a),.52,U(1.5,4),U(1.6,4),U(.62,2.1),7,.27)
 for l in range(3):
  grid(19,[(x,275+65*l,(-5 if j==0 else 18+13*l+sum(9*(.53**q)*sin(.036*(2**q)*x+l*3.62+q) for q in range(6)))) for j in [0,1] for x in range(-390,421)],811)
def shade():
 s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=True
 for m,name in enumerate(names):
  mat=bpy.data.materials.get(name)
  if not mat:continue
  rgb=tuple((c/255)**2.2 for c in bytes.fromhex(colors[m]));mat.diffuse_color=(*rgb,1);mat.use_nodes=True;T=mat.node_tree;B=T.nodes.get('Principled BSDF');B.inputs['Base Color'].default_value=(*rgb,1);B.inputs['Roughness'].default_value=.09 if m in [8,23,24] else .29 if m in [2,3,4,5,6,13,15,16,21] else .71
  if m in [6,13,15]:B.inputs['Metallic'].default_value=.69
  if m in [2,3,21]:B.inputs['Coat Weight'].default_value=.24
  a=T.nodes.new('ShaderNodeTexCoord');v=T.nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(54,54,2) if m in [2,18,3,21] else (2,12,1) if m in [8,23] else (24,24,24);n=T.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.0;t=T.nodes.new('ShaderNodeBump');t.inputs['Strength'].default_value=.24;t.inputs['Distance'].default_value=.002 if m!=11 else .097
  for f,i,o,j in [(a,'Object',v,0),(v,0,n,0),(n,'Fac',t,'Height'),(t,0,B,'Normal')]:T.links.new(f.outputs[i],o.inputs[j])
 s.world=bpy.data.worlds.new('晨雾');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.37,.48,.61,1)
 sun=bpy.data.lights.new('晨曦','SUN');sun.energy=6;sun.color=(1,.66,.35);sun.angle=.032;o=bpy.data.objects.new('晨曦',sun);s.collection.objects.link(o);o.rotation_euler=Vector((.81,.55,.29)).to_track_quat('Z','Y').to_euler()
