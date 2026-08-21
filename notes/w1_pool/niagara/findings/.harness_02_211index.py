import re,sys,urllib.parse,subprocess,random,json,os
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
HOST='https://niagara.211centralsouth.ca'
def get(url):
    r=subprocess.run(['curl','-sS','--compressed','-m','40','-A',UA,url],capture_output=True,text=True)
    return r.stdout
def parse(h):
    # each record block: detail link id + name
    out=[]
    for m in re.finditer(r'href="https://niagara\.211centralsouth\.ca/detail/(\d+)/[^"]*"[^>]*>(.*?)</a>',h,re.S):
        nm=re.sub(r'<[^>]+>','',m.group(2)).strip()
        out.append((m.group(1),nm))
    # dedupe preserving order
    seen=set();res=[]
    for i,n in out:
        if i in seen: continue
        seen.add(i);res.append((i,n))
    return res
def search(terms,lat=None,lng=None,loc='Niagara',sa='area',sd='100',topic=None,maxpages=60,exct='0'):
    q={'sa':sa,'searchLocation':loc,'sd':sd,'ss':'string','exct':exct}
    if terms is not None: q['searchTerms']=terms
    if topic is not None: q['topicPath']=topic
    if lat is not None: q['latitude']=lat;q['longitude']=lng
    qs=urllib.parse.urlencode(q)
    first=get(f'{HOST}/results/?{qs}')
    recs=parse(first)
    allr=list(recs)
    seen={i for i,_ in allr}
    page=0
    while True:
        page+=1
        if page>maxpages: break
        rnd=random.randint(1000000,11000000)
        h=get(f'{HOST}/wp-content/plugins/dataportal/ajax-results.php?{qs}&rnd={rnd}&p={page}')
        r=parse(h)
        new=[(i,n) for i,n in r if i not in seen]
        for i,n in new: seen.add(i)
        allr+=new
        if not r: break
    return allr
if __name__=='__main__':
    pass
