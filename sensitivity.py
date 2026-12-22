"""Causes of the deviation from the original implementation (Sect. 3.5) and guided-speed row of Table 4."""
from check_des import *
m=lambda l,k,**a: np.concatenate([r[1] for r in run(l,k,**a)]).mean()
ORIG=np.array([.04,.04,.2,1.39,1.95,1.94,2.37,2.99,3.03,3.17,3.68,4.06,4.42,4.92,5.22,5.21,5.92,6.45,7.28,11.22])  # bin means of Fig. 3a
X=[];B=[]
for l in(163,258):
    R=run(l,'conv'); x=np.concatenate([r[1] for r in R]); b=np.minimum((np.concatenate([r[2] for r in R])*20).astype(int),19); X.append(x);B.append(b)
    print(l,'mean %.2f; with original bin means %.2f'%(x.mean(),ORIG[b].mean()))
X=np.concatenate(X);B=np.concatenate(B); print('ratio check/original by 5%% bin:',[round(X[B==j].mean()/ORIG[j],2) for j in range(9,18)])
for a in({'snapshot':True},{'vs':1.55}): print(a,[round(m(l,'conv',**a),2) for l in(163,258)])
for vg in(2.0,1.35): print('guided speed',vg,[round(m(l,'guided',vg=vg),2) for l in(163,258)])
