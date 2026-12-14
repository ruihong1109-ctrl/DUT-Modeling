"""Bind the original line-numbered snippets to search tokens in Blender's text editor.
Only project modelling source is read, from the immutable recorded assembly."""
from pathlib import Path
import hashlib,json,datetime,re
from functools import lru_cache
name='05 · 逐步摘录'
base=Path('capture/layoutstaging7')
def sha(b):return hashlib.sha256(b).hexdigest()
def timecode(f):return f'{f//1800:02d}:{f//30%60:02d}:{f%30:02d}'
def tag(n):return '步骤 '+f'{n:04d}'
@lru_cache(1)
def transcript():
 data=[json.loads(x) for x in (base/'record.jsonl').read_text().splitlines()]
 stamp=json.loads(Path('build/record_timing.json').read_text())['steps']
 out=['凌水主校区　｜　分步记录与脚本摘录','',
  '在文本编辑器内搜索“步骤”加空格和四位编号，可找到过程片中对应的记录位置。',
  '条目依照总装顺序排列。左侧的时间是建模记录入点，右侧是构建程序写入网格快照的本地时间。',
  '脚本的研发、资料查找、分区试作、试渲与总装后的补校另计。分步时间码按播放节奏安排。',
  '行号和文件版本取自执行时留存的代码。带 > 的行为记录点，附近几行展示上下文。',
  '循环、复用函数和批量实例会多次经过同一记录点。下列片段供查阅，不能作为完整脚本运行。',
  '时间单位为分、秒、帧。快照日期为 '+data[0]['time'][:10]+'，校验串取原脚本 SHA-256 的前十位。','']
 code={};markers=len(data)
 assert markers==len(stamp)==1476
 prev=None
 for i,(e,meta)in enumerate(zip(data,stamp),1):
  st,ch,f,src,n=meta
  assert (st,ch,src,n)==(e['step'],e['ch'],e['source'],e['line'])and st==i
  rev=e['revision']
  if rev not in code:
   assert Path(rev).name==rev and rev.endswith('.py')
   b=(base/'code'/rev).read_bytes()
   digest=sha(b)[:10]
   assert rev.endswith('_'+digest+'.py')
   code[rev]=(digest,b.decode().splitlines())
  digest,ln=code[rev]
  assert 1<=n<=len(ln)
  dt=datetime.datetime.fromisoformat(e['time'])
  assert prev is None or dt>=prev
  prev=dt
  out.extend(['',f"{tag(st)}    {e['chapter']}    /    {e['action']}",
   f"  {timecode(f)}    第 {ch:03d} 章    /    {e['time'][11:]}    /    {src}    {e['fn']}()    [{digest}]",
   f"  当时累计 {e['faces']:,} 面，实例放置 {e['instances']:,} 次。"])
  for line in range(max(1,n-5),min(len(ln),n+3)+1):
   out.append(('  >'if line==n else'   ')+f" {line:04d}  "+ln[line-1].expandtabs(4).rstrip())
 text='\n'.join(out)
 assert text.count('\n  > ')==1476
 # Check the historical excerpts too, even when today's source tree is clean.
 unsafe = (r'[/\\](?:Users|var|private|home|tmp|opt|System|Volumes|Applications)[/\\]'
           r'|[.]codex[/\\]|(?:password|api[_-]?key|access[_-]?token)\s*[:=]')
 assert not re.search(unsafe,text,re.I)
 return text,len(code),markers
def add(s):
 import bpy
 txt,total,entries=transcript()
 t=bpy.data.texts.new(name);t.write(txt);t.use_module=False;t.use_fake_user=True;t.cursor_set(0,character=0)
 s['分步原文']=f'文本 05 · 逐步摘录收录 {total} 份脚本的 {entries:,} 处记录。可按四位步骤编号查找摘录。'
 print('STEP EXCERPTS',total,entries,len(txt),flush=True)
def verify(s):
 import bpy
 text,total,entries=transcript()
 t=bpy.data.texts[name];got=t.as_string()
 assert t.use_fake_user and not t.use_module and t.current_line_index==0
 assert sha(text.encode())==sha(got.encode()),(len(text),len(got))
 assert got.count('\n  > ')==1476
 assert all(tag(n)in got for n in (1,1042,1140,1148,1166,1195,1476))
 print('VERIFIED STEP EXCERPTS',total,entries,sha(got.encode()),flush=True)
 return entries
if __name__=='__main__':
 tx,c,ent=transcript()
 print(c,ent,len(tx),tx.count('\n'))
 print(tx[tx.index('步骤 1148'):tx.index('步骤 1149')])
