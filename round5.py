"""Round-5 additions: gate waits under both peak rates, one entry lane, fit range of eq. (6), equal daily demand."""
import numpy as np
from scipy.optimize import curve_fit
from check_des import *
ORIG=np.array([.04,.04,.2,1.39,1.95,1.94,2.37,2.99,3.03,3.17,3.68,4.06,4.42,4.92,5.22,5.21,5.92,6.45,7.28,11.22])
if __name__=='__main__':
    for lp in(237,258):
        for m,c in((25,.4),(6,.2)):
            r,w=pk(lp/2,m,c); av,h=gate(lp,m,c); print('peak %d veh/h, service %d s: rho %.2f, stationary %.1f s, time-dependent max 15 min %.1f s, daily mean %.1f s'%(lp,m,r,w,h.max(),av))
    for lp in(237,258):
        for m,c in((25,.4),(6,.2)): r,w=pk(lp,m,c); print('one lane',lp,m,'rho %.2f'%r,'wait %.1f'%w if r<1 else 'unstable')
    b=np.concatenate([np.minimum((np.concatenate([r[2] for r in run(l,'conv')])*20).astype(int),19) for l in(163,258)]); n=np.bincount(b,minlength=20).astype(float); x=np.arange(2.5,100,5)/100
    f=lambda x,a,k:a*np.exp(k*x)
    for lo in(0,3,4):
        s=slice(lo,None); q,_=curve_fit(f,x[s],ORIG[s],p0=(1.3,1.8),sigma=1/np.sqrt(n[s])); e=ORIG[s]-f(x[s],*q); mu=(n[s]*ORIG[s]).sum()/n[s].sum(); print('fit from bin',lo,'(%d%%)'%(5*lo),'a %.2f b %.2f R2 %.3f'%(*q,1-(n[s]*e**2).sum()/(n[s]*(ORIG[s]-mu)**2).sum()),'share of drivers %.3f'%(n[s].sum()/n.sum()))
    q=(1.32,1.84)
    lp=2517/IBAR; X=[np.concatenate([r[1] for r in run(lp,k)]).mean() for k in('conv','guided')]; print('weekend with 2,517 arrivals/day (lambda_p %.0f): conv %.2f guided %.2f'%(lp,*X))
