from bs4 import BeautifulSoup
import re,glob,os,json
allinfo={}
for f in sorted(glob.glob('ref/heights/*')):
 s=BeautifulSoup(open(f),'lxml')
 body=s.select_one('.v_news_content')
 if not body:continue
 title=s.title.get_text().split('-')[0]
 t=body.get_text().strip().replace('\xa0','')
 year=re.search('建成年份[：: ]*([0-9]+)',t)
 floors=re.search('层数[：: ]*(.{1,30}?层[^。；;\n]{0,12})',t)
 area=re.search('建筑面积[：: ]*([0-9,.]+)',t)
 dct=dict(year=year[1] if year else None,floors=floors[1] if floors else '',area=area[1] if area else '',url='https://news.dlut.edu.cn/info/1261/'+os.path.basename(f))
 allinfo[title]=dct
 print(title,dct['year'],dct['floors'],dct['area'],len(body.select('img')))
json.dump(allinfo,open('build/heights.json','w'),ensure_ascii=False,indent=1)
