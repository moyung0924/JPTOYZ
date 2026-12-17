import re,json,urllib.request,time,html,os
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'Mozilla/5.0'}
def g(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read()
        except Exception as e: err=e;time.sleep(2)
    raise err
h=g('https://gashapon.jp/schedule/?ym=202701').decode()
out=[]
for wk in h.split('<div class="week">')[1:]:
    t=re.sub('<[^>]+>','',wk.split('<small')[0]).strip()
    for m in re.finditer(r'<a class="c-card__link" href="([^"]+)" alt="([^"]*)">(.*?)</a>',wk,re.S):
        b=m.group(3);out.append(dict(week=t,jan=re.search(r'jan_code=(\d+)',m.group(1)).group(1),name=html.unescape(m.group(2)),img=re.search(r'src="([^"]+)"',b).group(1),price=(re.search(r'price--main">([\d,]+)',b) or [0,''])[1],cat=(re.search(r'data-category="(\w+)"',b) or [0,''])[1],re='再入荷' in b))
def det(x):
    p=g('https://gashapon.jp/products/detail.php?jan_code='+x['jan']).decode()
    i=p.find('pg-');t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',p,flags=re.S))))
    x['txt']=t;x['imgs']=sorted(set(re.findall(r'https://bandai-a\.akamaihd\.net/bc/img/model/b/\d+_\d+\.jpg',p)))
    return x
with ThreadPoolExecutor(4) as e: out=list(e.map(det,out))
json.dump(out,open('../list.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
