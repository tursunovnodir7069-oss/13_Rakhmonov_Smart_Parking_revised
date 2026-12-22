"""Third (check) implementation of the bay-search DES, 470-bay car park.
Explicit arrival profile, in-search bay competition, speed-dependent ramps, and the
time-dependent entry-gate queue.  Usage: python check_des.py  (NumPy only)"""
import heapq, json, sys
import numpy as np
CAP=np.array([82,80,80,78,76,74]); F=6; L=210.; TS,TG,TR=22.,14.,4.
T0,T1=8.,23.; DAYS=40; SEED=2026
def s(t): return .30+.45*np.exp(-(t-13)**2/6.48)+.70*np.exp(-(t-18.25)**2/8)
_g=np.linspace(T0,T1,30001); SMAX=s(_g).max(); IBAR=np.trapezoid(s(_g)/SMAX,_g)
def arrivals(lp,rng):
    n=rng.poisson(lp*(T1-T0)); t=np.sort(rng.uniform(T0,T1,n))
    return t[rng.uniform(size=n)<s(t)/SMAX]
SIG=np.sqrt(np.log(1.25)); MU=np.log(1.75)-SIG**2/2
def day(lp,seed,mode,p=.6,vs=1.35,vg=3.0,snapshot=False,fixed_pos=False):
    """returns arrival times, search times (min), occupancy at arrival. Times inside in seconds.
    fixed_pos=False: positions of the noticed bays are independent uniforms, as in (4);
    fixed_pos=True: every bay keeps its place, so the bays near the ramp fill first.
    snapshot=True: a driver sees the bays as they were at arrival and takes one at once."""
    rng=np.random.default_rng([SEED,seed]); a=arrivals(lp,rng); D=np.exp(MU+SIG*rng.standard_normal(len(a)))
    r2=np.random.default_rng([SEED,seed,1])
    free=[np.ones(c,bool) for c in CAP]; nf=CAP.copy(); pos=[(np.arange(c)+r2.uniform(size=c))/c for c in CAP]
    pos=[np.sort(x) for x in pos]
    tg=min(TG*3.0/vg,TS); out=np.full(len(a),np.nan); occ=np.zeros(len(a)); q=[(a[i]*3600,1,i,0,0.) for i in range(len(a))]; heapq.heapify(q)
    dep=[]                       # event types: 0 release, 1 arrival, 2 reach level
    while q:
        t,k,i,f,el=heapq.heappop(q)
        if k==0: free[f][i]=True; nf[f]+=1; continue
        if k==1: occ[i]=1-nf.sum()/470
        if mode=='guided':
            c=np.flatnonzero(nf>0)
            if len(c)==0: heapq.heappush(q,(t+10,3,i,0,el+10)); continue
            f=c[0]; b=np.flatnonzero(free[f])[0]; u=pos[f][b] if fixed_pos else r2.uniform(size=nf[f]).min(); T=el+TR+f*tg+u*L/vg
        else:
            if snapshot and nf.sum()==0: heapq.heappush(q,(t+10,3,i,0,el+10)); continue
            while True:
                fb=np.flatnonzero(free[f]); see=fb[r2.uniform(size=len(fb))<p]
                if len(see): b=see[0]; u=pos[f][b] if fixed_pos else r2.uniform(size=len(see)).min(); T=el+u*L/vs; break
                el+=L/vs+TS; f=(f+1)%F
                if not snapshot: heapq.heappush(q,(t+L/vs+TS,2,i,f,el)); T=None; break
            if T is None: continue
        free[f][b]=False; nf[f]-=1; out[i]=T
        start=a[i]*3600+(T if not snapshot else 0)
        heapq.heappush(q,(start+D[i]*3600,0,b,f,0.))
    return a,out/60,occ
def run(lp,mode,days=DAYS,**k): return [day(lp,d,mode,**k) for d in range(days)]
def gate(lp,mean,cv,lanes=2,days=2000,seed=7):
    """FCFS queue with time-dependent arrivals; mean wait by clock time"""
    rng=np.random.default_rng(seed); k=1/cv**2; h=[[] for _ in range(60)]; tot=0;n=0
    for d in range(days):
        a=arrivals(lp/lanes,rng)*3600; S=rng.gamma(k,mean/k,len(a)); w=0.; W=np.zeros(len(a))
        for i in range(1,len(a)): w=max(0.,w+S[i-1]-(a[i]-a[i-1])); W[i]=w
        tot+=W.sum(); n+=len(a); b=((a/3600-T0)*4).astype(int)
        for j in np.unique(b): h[j].append((W[b==j].sum(),(b==j).sum()))
    m=np.array([sum(x[0] for x in y)/max(1,sum(x[1] for x in y)) for y in h])
    return tot/n,m
def pk(lam_h,mean,cv):
    l=lam_h/3600; r=l*mean; return r,l*mean**2*(1+cv**2)/(2*(1-r))
if __name__=='__main__':
    for nm,lp in(('WD',163),('WE',258)):
        print(nm,'daily arrivals',round(lp*IBAR,1),'max hourly mean',max(np.trapezoid(s(x)/SMAX,x)*lp for x in(np.linspace(u,u+1,201) for u in np.arange(8,22.01,.25))))
        for mode in('conv','guided'):
            R=run(lp,mode); x=np.concatenate([r[1] for r in R]); t=np.concatenate([r[0] for r in R]); o=np.concatenate([r[2] for r in R])
            pk_=(t>16.5)&(t<20); oc=[o[(t>17)&(t<19.5)].mean()]
            print(nm,mode,len(x),'mean %.2f sd %.2f med %.2f p95 %.2f peak %.2f occ17-19.5 %.3f'%(x.mean(),x.std(),np.median(x),np.percentile(x,95),x[pk_].mean(),oc[0]))
    print('gate steady state',{(l,m):tuple(round(v,3) for v in pk(l/2,m,c)) for l in(163,236,258) for m,c in((25,.4),(6,.2))})
    for nm,lp in(('WD',163),('WE',258)):
        for m,c in((25,.4),(6,.2)):
            av,h=gate(lp,m,c); print(nm,m,'daily mean wait %.1f s, max 15-min %.1f s at %.2f h'%(av,h.max(),T0+h.argmax()/4+.125),'17:45-18:45 mean %.1f'%h[39:43].mean())
