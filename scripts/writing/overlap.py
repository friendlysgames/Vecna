"""Percent of read-aloud and speech shared (4-word runs) with an old draft, the book and the last commit.
Run from the repository root: overlap.py <old-draft.md> <page.md> ..."""
import re,sys,html,json,subprocess
W=lambda t:re.findall(r"[a-z']+",t.lower().replace('’',"'"))
def S(t):
    w=W(t); return {tuple(w[i:i+4]) for i in range(len(w)-3)}
D=S(html.unescape(re.sub(r'<[^>]+>','',open(sys.argv[1]).read())))
src=json.dumps(json.load(open('sources/adventure-veor.json')),ensure_ascii=False); V=S(re.sub(r'\{@\w+ ([^|}]*)[^}]*\}',r'\1',src).replace('\\"','"'))
def p(t,X):
    w=W(t); c=[0]*len(w)
    for i in range(len(w)-3):
        if tuple(w[i:i+4]) in X: c[i:i+4]=[1]*4
    return round(100*sum(c)/max(1,len(w)))
print('read-aloud+quotes % shared with: old draft | book | last commit')
for f in sys.argv[2:]:
    s=open(f).read(); t='\n'.join(re.findall(r'\[!readaloud\]\n((?:>.*\n?)+)',s))+' '.join(re.findall(r'"([^"\n]{15,})"',s))
    try: o=S(subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True,check=True).stdout)
    except Exception: o=set()
    print(p(t,D),p(t,V),p(t,o),f.split('/')[-1])
