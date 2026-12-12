import numpy as np,subprocess as sp,json,sys,re
from scipy.interpolate import CubicSpline
from pathlib import Path
root=Path('playback');c=np.load('cam.npy'); curve=CubicSpline(np.arange(709),c[:709],axis=0,bc_type=('not-a-knot',(1,np.zeros(6))))
for name in sys.argv[1:]:
 path=root/(name+'.mp4');fps=60 if name.endswith('60') else 24
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,time_base,nb_frames,sample_rate,channels,duration:format=duration,size','-of','json',str(path)]));v,a=probe['streams'];assert a['sample_rate']=='48000' and a['channels']==2 and float(a['duration'])==float(v['duration'])==30 and int(v['nb_frames'])==fps*30 and v['r_frame_rate']==f'{fps}/1'
 ts=np.array(sorted(int(l) for l in sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',str(path)]).splitlines()));assert np.all(np.diff(ts)==np.diff(ts)[0]) and ts.size==fps*30 and ts[0]==0
 unique=sp.check_output(['ffmpeg','-xerror','-v','error','-i',str(path),'-an','-vf','scale=160:90','-f','framemd5','-']).decode().splitlines();hashes=[r.split(',')[-1].strip() for r in unique if not r.startswith('#')];assert len(hashes)==fps*30
 frames=curve(np.minimum(708,np.arange(fps*30)*24/fps));delta=np.diff(frames,axis=0);probe['audit']={'frames':len(hashes),'uniform_pts':True,'motion_duplicate_pairs':sum(a==b for a,b in zip(hashes[:int(fps*29.5)-1],hashes[1:])), 'max_yaw_step':float(abs(delta[:,3]).max()),'max_distance_step':float(np.linalg.norm(delta[:,:3],axis=1).max()),'max_original_pose_error':float(np.max(abs(curve(np.minimum(708,np.arange(720)))-c)))};print(probe);(root/(name+'.json')).write_text(json.dumps(probe,indent=2))
