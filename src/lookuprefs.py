from research import *
def matches(terms):
 seen=set();base=Path('ref/search');output=[]
 for f in sorted(base.glob('*.review.json')):
  n=f.name.split('.')[0];fn=base/(n+'.json')
  if not fn.exists():continue
  refs={}
  for z in json.load(open(fn)).values():
   if type(z)!=dict:continue
   for m in z.get('links',[]):
    refs[m.get('ref')]=m.get('label','')
  for i,s in enumerate(json.load(open(f))):
   if not re.search(terms,refs.get(s['source'],'')):continue
   if s['digest'] in seen:continue
   seen.add(s['digest']);s['key']=n+' #'+str(i)
   output.append(s)
 return output
if __name__=='__main__':
 q=matches(sys.argv[2])
 print(len(q))
 sheets(sys.argv[1],q[:int(sys.argv[3])])

