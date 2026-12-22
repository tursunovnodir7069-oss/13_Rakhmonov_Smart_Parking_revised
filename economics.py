"""Monte Carlo appraisal (Sects. 2.6, 3.4): guidance only (search) against search + gate."""
import numpy as np
rng=np.random.default_rng(2026); n=10000; tri=lambda a,b,c:rng.triangular(a,b,c,n)
V=np.array([64823,100676])/40; w=np.array([5/7,2/7]); Dm=30.42
d_search=np.array([2.43,4.13]); d_all=np.array([2.94,5.09])
se_t=np.array([.03,.05])/2.02                      # SE of the mean daily saving (Table 3)
VOT=tri(30,40,50)*1e3; q=tri(1,1.4,1.8); Pf=tri(7,8,10)*1e3
I0=220.2e6*rng.uniform(.95,1.25,n); OM=I0*tri(8,10,15)/100/12; r=tri(12,14,18)/100; rm=(1+r)**(1/12)-1; dem=tri(.85,1,1.15)
def H(d): 
    dt=d+rng.standard_normal((n,2))*se_t; vv=V*(1+rng.standard_normal((n,2))*.004)
    return Dm*(w*vv*dt).sum(1)/60*dem
def calc(B):
    m=np.arange(1,85); df=(1+rm[:,None])**-m; cf=(B-OM)[:,None]*df; c=cf.cumsum(1)-I0[:,None]
    pay=np.where((c>0).any(1),(c>0).argmax(1)+1,999); return c[:,-1],pay
base=lambda d:Dm*(w*V*d).sum()/60
for nm,d in(('search only',d_search),('search+gate',d_all)):
    h=H(d); L=h*q
    print(nm,'H=%.0f h, vehicles=%.0f'%(base(d),Dm*(w*V).sum()),'fuel L %.0f, mln UZS %.1f, CO2 t %.2f, time value %.1f'%(base(d)*1.4,(h*q*Pf).mean()/1e6,base(d)*1.4*2.31/1e3,(h*VOT).mean()/1e6))
    for lab,B in(('fuel',h*q*Pf),('fuel+time',h*(q*Pf+VOT))):
        npv,pay=calc(B); print('  ',lab,'NPV mean %.2f bln [%.2f;%.2f] min %.2f'%(npv.mean()/1e9,*np.percentile(npv,[5,95])/1e9,npv.min()/1e9),'payback %.1f [%d;%d]'%(pay.mean(),*np.percentile(pay,[5,95])))
ann=rm/(1-(1+rm)**-84); need=I0*ann+OM; print('I0 mean %.1f mln, O&M %.2f mln/month, operator break-even %.2f mln/month [%.1f;%.1f] = %.0f UZS per visit'%(I0.mean()/1e6,OM.mean()/1e6,need.mean()/1e6,*np.percentile(need,[5,95])/1e6,(need/(Dm*(w*V).sum()*dem)).mean()))
