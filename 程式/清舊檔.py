# 日本迷 清舊檔：每條片只留最新嘅成片 mp4，其餘舊版片、預覽版、中間檔（frames/wav）同舊 片vN 資料夾永久刪除。
# 程式、圖片、文字、mp3 錄音全部保留。唔掂 參考 資料夾。
# 用法：python 清舊檔.py          → 只列出（唔刪）
#       python 清舊檔.py --del    → 永久刪除
#       python 清舊檔.py --del --days 2 → 只刪 2 日前或更舊嘅檔
import os,re,sys,time,shutil
ROOT=r'C:\每日新聞\日本頻道_樣板\日本迷_成片'
DEL='--del' in sys.argv
DAYS=float(sys.argv[sys.argv.index('--days')+1]) if '--days' in sys.argv else 0
now=time.time()
def old(p): return now-os.path.getmtime(p)>=DAYS*86400
def size(p):
    if os.path.isfile(p): return os.path.getsize(p)
    return sum(os.path.getsize(os.path.join(a,f)) for a,_,fs in os.walk(p) for f in fs)
def ver(n):
    m=re.search(r'_日本迷_v(\d+)\.mp4$',n);return int(m.group(1)) if m else -1
out=[];KEEPALL=set()
for film in sorted(os.listdir(ROOT)):
    fd=os.path.join(ROOT,film)
    if not os.path.isdir(fd): continue
    allf=[os.path.join(a,f) for a,ds,fs in os.walk(fd) if '參考' not in a for f in fs]
    finals=[p for p in allf if ver(os.path.basename(p))>=0]
    top=max((ver(os.path.basename(p)) for p in finals),default=-1)
    keep=set()
    best=[p for p in finals if ver(os.path.basename(p))==top]
    if best: keep.add(sorted(best,key=lambda p:('交付' not in p,len(p)))[0])  # 留交付入面嗰個
    KEEPALL.update(keep)
    # 舊 片vN 資料夾（留最新一個）
    pv=[d for d in os.listdir(fd) if os.path.isdir(os.path.join(fd,d)) and re.fullmatch(r'片(v\d+)?',d)]
    nv=lambda d:int(d[2:]) if d!='片' else 0
    deldirs=[os.path.join(fd,d) for d in pv if len(pv)>1 and nv(d)<max(map(nv,pv))]
    deldirs+=[os.path.join(fd,d) for d in os.listdir(fd) if os.path.isdir(os.path.join(fd,d)) and re.fullmatch(r'(seg|sub|page)\d*|音樂試聽\d*',d)]
    for d in deldirs: out.append(d)
    for p in allf:
        if any(p.startswith(d+os.sep) for d in deldirs) or p in keep: continue
        if p.lower().endswith(('.mp4','.wav')): out.append(p)
out=[p for p in out if old(p)]
tot=0
for p in out:
    s=size(p);tot+=s;print(f'{s/1048576:9.1f}MB  {p}')
print(f'合共 {len(out)} 項，{tot/1073741824:.2f} GB')
if DEL:
    bad=0
    for p in out:
        if any(k==p or k.startswith(p+os.sep) for k in KEEPALL): continue  # 保險：最新成片唔刪
        try:
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
        except Exception as e: bad+=1;print('刪唔到',p,e)
    print('已永久刪除' + (f'，{bad} 項刪唔到' if bad else ''))
