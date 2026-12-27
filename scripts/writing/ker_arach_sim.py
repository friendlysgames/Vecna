"""Simplified fight simulation for drafts/ker-arach-boss.md. Party hit points, AC and damage are
typical level 11 guesses, and healing is not counted. LASH: Ylellith's attacks. LURE: party picks the target."""
import random,statistics as st
LASH=1
ATK=8   # Ker-arach's attack bonus at CR 8
LURE=False
R=random.random; d=lambda n,s:sum(random.randint(1,s) for _ in range(n))
def fight(mode='body',H1=152,H2=152,ac1=17,ground=13,ac2=15,bite=lambda:d(1,10)+5+d(2,12),claw=lambda:d(2,6)+5,breath=(3,3),yl=True,cutline=True,shp=30,heal=8,scr=4,five=False,ylhp=153):
    P={'Anya':[17,79],'Dae':[21,97],'Rud':[18,80],'Mor':[16,90]}
    if five: P['Rit']=[15,75]
    hp={k:v[1] for k,v in P.items()}; mx=sum(hp.values()); s={'t':0,'dn':0}
    def hurt(k,x):
        x=min(max(0,int(x)),hp[k]); hp[k]-=x; s['t']+=x
        if hp[k]==0 and x: s['dn']+=1
    al=lambda:[k for k in P if hp[k]>0]
    def dmg(k,ac,r):   # one PC's turn against AC
        if k in('Anya','Rit'): return random.choice([22,28,30,14])
        hit,f,n={'Dae':(11,lambda:d(2,8)+7,2),'Rud':(9,lambda:d(1,10)+5,3+(r<=4)),'Mor':(9,lambda:d(2,10)+4,1)}[k]
        t=0
        for _ in range(n):
            q=random.randint(1,20)
            if q==20 or q+hit>=ac: t+=f()+(f() if q==20 else 0)
        if k=='Dae' and r<=4 and t: t+=d(3,8)
        return t
    A=lambda k,b:random.randint(1,20)+b>=P[k][0]
    H=H1; Y=ylhp if yl else 0; r=0; grounded=0; ylr=0
    while H>0 and al():
        r+=1; lim=al(); random.shuffle(lim)
        # Ker-arach
        if r==2:
            for k in lim[:2]: hurt(k,(d(breath[0],10)+d(breath[1],10))*(1 if R()<.45 else .5))
        else:
            if LURE: lim.sort(key=lambda k:-P[k][0])
            for i,k in enumerate(lim[:2 if grounded else 3]):
                if A(k,ATK): hurt(k,bite() if i==0 else claw())
        hang=random.choice(al()) if al() and R()<.55 and not grounded else None
        if Y>0 and r>1 and al():
            for k in random.sample(al(),min(LASH,len(al()))):
                if A(k,8): hurt(k,d(6,6)+4)
        up=False; hits=0; line=15; react=2; ordr=al(); random.shuffle(ordr)
        for k in ordr:
            if hp[k]<=0: continue
            if k==hang and R()<.5: # still stuck
                if up and react: 
                    react-=1
                    if A(k,ATK): hurt(k,bite())
                continue
            if grounded==0 and cutline and line>0 and not up and hits==0 and k!='Dae' and R()<.7:
                grounded=2; up=False; x=.6*dmg(k,ground,r)+d(3,6); H-=x
                if H<=0: break
                continue
            if Y>0 and (up or R()<.5):
                x=dmg(k,15,r); Y-=x*(.75 if react else 1); continue
            if up and k in('Dae','Rud'): continue
            x=dmg(k,ground if grounded else ac1,r); H-=x
            if x: hits+=1
            if hits>=2 and not grounded and react: react-=1; up=True
            if H<=0: break
        grounded=max(0,grounded-1)
    r1=r; t1=s['t']; ydead=Y<=0
    H=H2; S=[shp]*4
    while H>0 and any(x>0 for x in S) and al():
        r+=1; lim=al(); random.shuffle(lim)
        nn=sum(x>0 for x in S)
        for i,k in enumerate(lim[:3 if nn>2 else 2]):
            if A(k,ATK): hurt(k,bite() if i==0 else claw())
        react=2
        for k in al():
            if hp[k]<=0: continue
            go= mode=='strands' or (mode=='mix' and k in('Anya','Mor','Rit'))
            if go and any(x>0 for x in S):
                i=[j for j in range(4) if S[j]>0][0]; x=dmg(k,13,r); S[i]-=x*(1.5 if k=='Anya' else 1)
                if react and R()<.7:
                    react-=1
                    if A(k,ATK): hurt(k,claw())
            else:
                H-=dmg(k,ac2,r)
                if react and R()<.6:
                    react-=1
                    if A(k,ATK): hurt(k,claw())
            if H<=0: break
        n=sum(x>0 for x in S)
        if H>0 and n:
            H=min(H2,H+heal*n)
            for k in al(): hurt(k,d(n,scr))
    return s['t']/mx,s['dn'],r1,r-r1,not al(),t1/mx,ydead
def run(n=4000,**k):
    X=[fight(**k) for _ in range(n)]; m=lambda i:st.mean(x[i] for x in X)
    return f"loss {100*m(0):3.0f}% (ph1 {100*m(5):3.0f}%) downs {m(1):.2f} rounds {m(2):.1f}+{m(3):.1f} wipe {100*m(4):.1f}% yl dead {100*m(6):.0f}%"
if __name__=='__main__':
    q=dict(ylhp=90,heal=5,scr=4,H1=123,H2=123,breath=(2,2),claw=lambda:d(1,10)+5,bite=lambda:d(1,10)+5+d(2,8),shp=25)
    for cut in(True,False):
        for m in('body','mix','strands'): print('cuts the line' if cut else 'ignores the line',m,run(mode=m,cutline=cut,**q))
