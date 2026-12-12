import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from scipy.interpolate import PchipInterpolator
from pathlib import Path
R=48000;N=R*30;t=np.arange(N)/R;rng=np.random.default_rng(304);U=rng.uniform;pi=np.pi
mix=np.zeros((N,2));sends=mix.copy()
def noise(n,lo,hi):
 y=sosfilt(butter(3,[lo,hi],btype='bandpass',fs=R,output='sos'),rng.standard_normal(n));return y/y.std()
def slow(rate):
 x=np.arange(0,31+1/rate,1/rate);return PchipInterpolator(x,U(.22,1,len(x)))(t)
def put(sec,a,pan,wet=.26):
 i=int(sec*R);n=min(len(a),N-i);v=a[:n,None]*np.sqrt([.5-.5*pan,.5+.5*pan]);mix[i:i+n]+=v;sends[i:i+n]+=wet*v
lake=PchipInterpolator([0,4,7,10,14,18,23,25,28,30],[1,.88,.56,.08,.1,.05,.01,.15,.73,.96])(t)
wind=PchipInterpolator([0,7,11.5,15,19,23.4,27,30],[.72,.92,.22,1,.53,.28,.77,.86])(t)
for pan in [-.86,.85,-.12]:
 put(0,wind*(noise(N,57,268)*.031*(.38+slow(.6))+noise(N,315,1430)*.012*slow(.82)+noise(N,2000,7400)*.0037*slow(1.7)),pan,.04)
 put(0,lake*(noise(N,123,590)*.028*slow(1.2)+noise(N,680,3900)*.017*slow(2.8)+noise(N,1900,7900)*.008*slow(5.1)),pan,.07)
for sec in U(0,30,630):
 w=lake[int(sec*R)];a=np.arange(int(R*U(.045,.17)))/R;freq=U(360,2380);p=2*pi*freq*a*(1+U(.05,.32)*a/a[-1]);env=np.maximum(0,np.sin(pi*a/a[-1]))**.75*np.exp(-5*a/a[-1]);put(sec,env*w*U(.009,.056)*(np.sin(p)+.45*noise(len(a),390,2460)),U(-.98,.98),.15)
for s,pan,amp,pitch in [(1.72,-.67,.034,1.07),(5.18,.55,.018,.88),(13.8,-.55,.022,.95),(17.2,.72,.012,1.22),(26.25,.38,.021,1.05),(28.04,-.6,.017,.83)]:
 for j in range(rng.integers(3,6)):
  x=np.arange(int(R*U(.084,.265)))/R;q=x/x[-1];f=PchipInterpolator([0,.31,.64,1],U([1800,2420,2100,1430],[2600,3400,3250,2440]))(q)*pitch+49*np.sin(2*pi*x*37);p=2*pi*np.cumsum(f)/R
  put(s,amp*np.sin(pi*q)**1.8*(np.sin(p)+.14*np.sin(2*p)),pan,.85);s+=x[-1]+U(.028,.204)
for start,freq,v,pan in [(7.16,1158,.027,.56),(7.41,1534,.014,.45),(14.98,1273,.015,-.7),(18.75,1487,.022,.77),(19.26,1128,.012,.36),(24.9,1273,.013,-.51),(25.19,1528,.009,-.68)]:
 x=np.arange(3*R)/R;a=0
 for k,b in enumerate([1,1.008,1.473,2.134,2.701,3.98,5.329]):a+=np.sin(2*pi*freq*b*x)*[1,.34,.4,.23,.15,.08,.05][k]*np.exp(-(2.2+.52*k)*x)
 put(start,v*a*(1-np.exp(-740*x)),pan,.66)
for start,midi,vol in [(.53,38,.055),(3.61,57,.028),(6.35,64,.021),(10.78,45,.044),(12.05,52,.018),(15.8,59,.031),(20.7,57,.023),(22.41,64,.017),(25.58,38,.045),(26.9,50,.022)]:
 x=np.arange(7*R)/R;freq=440*2**((midi-69)/12);a=0
 for k in range(1,17):
  phase=2*pi*freq*k*(1+.000047*k*k)*(x+.00055*(1-np.exp(-12*x))+.00005*np.sin(2*pi*4*x))
  a+=np.sin(phase)*np.sin(.71*k)*np.exp(-(.77+.185*k)*x)/k**.83
 put(start,vol*a*(1-np.exp(-230*x)),U(-.27,.27),.75)
for ch in range(2):
 x=np.arange(2*R)/R;ir=noise(len(x),213,5290)*np.exp(-4.15*x)*(1-np.exp(-119*x));ir[:1230]=0;ir*=.43/np.linalg.norm(ir);mix[:,ch]+=fftconvolve(sends[:,ch]*.77+sends[:,1-ch]*.23,ir)[:N]
fade=np.clip(t/.66,0,1)*np.clip((30-t)/1.25,0,1);mix*=np.sin(.5*pi*fade[:,None])**2;mix*=min(.73/np.max(abs(mix)),.063/mix.std());print('peak rms',np.max(abs(mix)),mix.std());assert np.isfinite(mix).all();wavfile.write('audio/ambient.wav',R,mix.astype('float32'))

