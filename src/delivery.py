"""Mux the two original native 30p edits. Atomic, no picture generation or recompression."""
import os,sys,subprocess,json,time,hashlib,re
from pathlib import Path
from editlist import plan
from workbook import parts,BODY
from projector import checksize
import soundfile as sf
fps=30
D=Path('reel')
OUT=D/'masters'
OUT.mkdir(exist_ok=True)
CUTS={1:'晨光 · 主楼前广场',4:'玉兰与教学楼',6:'海川楼与海涵楼',12:'修齐路',14:'船模拖曳水池',17:'修远路桥与凌水湖',20:'荷花与水鸟',25:'西山银杏路',28:'体育场与图书馆',30:'学生文化中心',33:'伯川图书馆与暮色'}
def timecode(f):return '%02d:%02d:%02d.%02d'%(f//108000,f//1800%60,f//30%60,f%30)
def layout(mode):
 if mode=='campus':
  clips=[(D/'graded'/(f'{i:02d}_{key}.mp4'),n)for i,key,name,begin,n in plan()]
  chapters=[(start,CUTS[i])for i,k,t,start,n in plan()if i in CUTS]
  total=5400;audio=Path('build/audio/film_mix.wav')
  title='凌水流光 · 大连理工大学凌水主校区'
  scope='35 个三维镜头，从晨光到暮色。Blender Cycles 渲染。'
 elif mode=='record':
  root=D/'process';clips=[(root/'prologue.mp4',1170)];chapters=[(0,'序 · 早期工作台快照')]
  for i,c,d,begin,end,label in parts():
   clips.append((root/f'part{i:02d}.mp4',end-begin))
   chapters.append((1170+begin,'%02d · %s'%(i,label)))
  clips.append((root/'epilogue.mp4',1727))
  chapters.append((1170+BODY,'回看与修订 · 校门和在建工程'))
  chapters.append((1170+BODY+647,'回看与修订 · 台阶与花木'))
  chapters.append((1170+BODY+917,'回看与修订 · 成片镜头'))
  timing=json.loads(Path('build/record_timing.json').read_text())
  record=json.loads((root/'epilogue.json').read_text())['segments']
  assert len(chapters)==38 and all(record[key]['frames']==length for key,length in timing['post'])
  assert [record[k]['first']for k in ['pair0','pair1','pair2','pair3','pair4','pair5']]==[107,287,467,647,782,917]
  total=67500;audio=Path('build/audio/desk_mix.wav')
  title='从空场景开始 · 凌水主校区建模记录'
  scope='早期工作台快照与离线网格回放。326 章，1,476 步。右栏列出每次记录时的脚本位置。'
 else:raise KeyError(mode)
 assert sum(n for _,n in clips)==total
 return clips,chapters,total,audio,title,scope
def mux(mode,test=0):
 clips,chapters,total,audio,title,scope=layout(mode)
 key=mode
 if test:
  key=mode+'_draft'
  clips=clips[:test]
  total=sum(n for p,n in clips)
  chapters=[v for v in chapters if v[0]<total]
  audio=Path('build/audio/film_mix.wav')
 assert clips and chapters and chapters[0][0]==0
 for movie,n in clips:
  m=movie.with_suffix('.json');log=json.load(open(m))
  assert log['frames']==n and movie.stat().st_size==log['size'],(movie,n)
  assert checksize(movie,n)
 info=sf.info(str(audio))
 if not test:assert info.samplerate==48000 and info.frames==total*1600 and info.channels==2,(info,total)
 listing=OUT/(key+'.ffconcat');meta=OUT/(key+'.ffmetadata');track=OUT/(key+'.mp4')
 tmp=track.with_suffix('.part.mp4')
 listing.write_text('ffconcat version 1.0\n'+''.join("file '%s'\nduration %.6f\n"%(v.resolve(),n/fps)for v,n in clips))
 desc=[';FFMETADATA1','title='+title,'album=大连理工大学 · 凌水主校区','genre=校园建筑','date=2026','comment='+scope+' 地图 © OpenStreetMap contributors (ODbL 1.0) — https://www.openstreetmap.org/copyright。配乐单音源自 Versilian Studios VCSL、VSCO 2 CE (CC0)。']
 for j,(f,t)in enumerate(chapters):
  z=chapters[j+1][0]if j+1<len(chapters)else total
  assert f<z
  desc+=['[CHAPTER]','TIMEBASE=1/30','START='+str(f),'END='+str(z),'title='+t]
 meta.write_text('\n'.join(desc)+'\n')
 sub=['env/ffmpeg','-nostdin','-y','-loglevel','warning','-hide_banner','-xerror',
  '-f','concat','-safe','0','-auto_convert','1','-i',str(listing)]
 if test:sub+=['-stream_loop','-1','-t',str(total/fps)]
 sub+=['-i',str(audio),'-f','ffmetadata','-i',str(meta),
  '-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2',
  '-c:v','copy','-bsf:v','h264_metadata=sample_aspect_ratio=1/1:video_full_range_flag=0:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1',
  '-tag:v','avc1','-c:a','aac','-b:a','320k'if mode=='campus'else '224k','-ar','48000','-ac','2','-threads:a','2',
  '-movflags','+faststart+write_colr','-video_track_timescale','30000','-movie_timescale','30000',
  '-color_primaries:v','bt709','-color_trc:v','bt709','-colorspace:v','bt709','-color_range:v','tv',
  '-metadata:s:v:0','handler_name=凌水主校区 · '+('三维渲染'if mode=='campus'else '网格回放'),
  '-metadata:s:v:0','language=zho','-metadata:s:a:0','handler_name='+('配乐与环境声'if mode=='campus'else '原声配乐'),'-metadata:s:a:0','language=zxx',
  '-max_muxing_queue_size','4096',str(tmp)]
 t0=time.time()
 print('MUX',key,total,'frames',len(clips),'cuts',len(chapters),'chapters',flush=True)
 subprocess.run(sub,check=True)
 assert checksize(tmp,total)
 tmp.replace(track)
 doc=dict(name=track.name,bytes=track.stat().st_size,title=title,frames=total,seconds=total/30.,audio=str(audio),clips=[(p.name,n)for p,n in clips],chapters=chapters,command=sub)
 track.with_suffix('.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2))
 print('MASTER',track,total,track.stat().st_size,round(time.time()-t0,2),flush=True)
if __name__=='__main__':mux(sys.argv[1],int(sys.argv[2])if len(sys.argv)>2 else 0)

