"""Observe a site's old/new text while a release runs. One request per interval."""
import argparse,csv,time,datetime,urllib.request,urllib.error,statistics,collections
from bs4 import BeautifulSoup
parser=argparse.ArgumentParser()
parser.add_argument('url')
parser.add_argument('old')
parser.add_argument('new')
parser.add_argument('--samples', type=int,default=180)
parser.add_argument('--interval',type=float,default=2)
parser.add_argument('--out',default='probe.csv')
args=parser.parse_args()
if not (1<=args.samples<=900 and args.interval>=1) or not args.url.startswith(('https://','http://127.0.0.1:')):
    parser.error('Dùng HTTPS hoặc localhost, 1–900 mẫu, cách nhau ít nhất 1 giây.')
if not args.old or not args.new or args.old in args.new or args.new in args.old:
    parser.error('Dùng hai cụm riêng biệt, không chứa nhau.')
counts=collections.Counter()
elapsed=[]
with open(args.out,'x',encoding='utf8',newline='') as file:
    log=csv.writer(file)
    log.writerow(['utc','status','version','ms'])
    for n in range(args.samples):
        now=datetime.datetime.now(datetime.timezone.utc).isoformat()
        start=time.perf_counter()
        try:
            req=urllib.request.Request(args.url,headers={'Cache-Control':'no-cache','User-Agent':'CloudNote-course-probe/1.0'})
            with urllib.request.urlopen(req,timeout=8) as r:
                code=r.status
                html=r.read().decode('utf8',errors='replace')
            ms=round((time.perf_counter()-start)*1000,1)
            text=BeautifulSoup(html,'html.parser').get_text(' ',strip=True)
            old,new=args.old in text,args.new in text
            version='old' if old and not new else 'new' if new and not old else 'unknown'
        except (urllib.error.URLError,TimeoutError,OSError) as ex:
            code=getattr(ex,'code',0)
            version='error'
            ms=round((time.perf_counter()-start)*1000,1)
        counts[version]+=1
        elapsed.append(ms)
        log.writerow([now,code,version,ms]);file.flush()
        print(n+1,code,version,ms,'ms',flush=True)
        if n+1<args.samples:time.sleep(args.interval)
print(dict(counts),'median_ms',statistics.median(elapsed))
if counts['error'] or counts['unknown'] or not counts['old'] or not counts['new']:
    raise SystemExit('Chưa chứng minh được chuyển bản sạch. Kiểm tra dữ liệu CSV.')
