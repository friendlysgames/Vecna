"""Phrases and habits repeated across pages. Run: repeats.py <page.md> ..."""
import re,sys,collections
F=sorted(sys.argv[1:])
W=lambda t:re.findall(r"[a-z']+",t.lower())
G=collections.defaultdict(set); Q=collections.defaultdict(set)
pats={'as if/though':r'\bas (?:if|though)\b','the way a/you':r'\bthe way (?:a|an|you|another|people|other)\b','like a':r'\blike (?:a|an|the)\b','somebody/someone':r'\b(?:somebody|someone)\b','nobody':r'\bnobody\b','in the middle of':r'in the middle of','and then':r'\band then\b','doesn\'t look up':r"look(?:s|ing)? up",'both hands':r'both hands','for a moment':r'for a moment','one of them':r'one of them','goes on':r'\bgoes on\b','still':r'\bstill\b'}
cnt=collections.defaultdict(list); op=collections.defaultdict(list)
for f in F:
    s=open(f).read(); n=f.split('/')[-1][:6]
    for b in re.findall(r'\[!readaloud\]\n((?:>.*\n?)+)',s):
        nar='\n'.join(l[2:] for l in b.split('\n') if not l.startswith('> >')); w=W(nar)
        for i in range(len(w)-4): G[' '.join(w[i:i+5])].add(n)
        if w: op[' '.join(w[:2])].append(n)
        for k,p in pats.items(): cnt[k]+= [n]*len(re.findall(p,nar,re.I))
    for q in re.findall(r'"([^"\n]{20,})"',s):
        w=W(q)
        for i in range(len(w)-3): Q[' '.join(w[i:i+4])].add(n)
print('NARRATION 5-word phrases on 2+ pages'); [print(' ',k,sorted(v)) for k,v in sorted(G.items(),key=lambda x:-len(x[1])) if len(v)>1][:60]
print('OPENINGS'); print({k:v for k,v in op.items() if len(v)>3})
print('HABITS'); [print(' ',k,len(v),collections.Counter(v).most_common(7)) for k,v in cnt.items()]
print('SPEECH 4-word phrases on 3+ pages'); [print(' ',k,sorted(v)) for k,v in sorted(Q.items(),key=lambda x:-len(x[1])) if len(v)>2][:30]
