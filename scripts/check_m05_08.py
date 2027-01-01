"""Independent numerical spot checks for M05–M08. Python 3, standard library only."""
from math import sqrt

def pv(flows,r):
    total=0
    for f in reversed(flows):
        total=f+total/(1+r)
    return total

def verify():
    n=0
    def check(name, actual, target, tol=0.005001):
        nonlocal n
        if abs(actual-target)>tol:
            raise ValueError(f"{name}: {actual} ≠ {target}")
        n+=1

    # R1 and R2. Use cash tax rather than depreciation add-back for operating flows.
    check('R1 M07',107/1.10,97.27)
    cash=88-(88-60)*.25
    check('R2 M05 NPV',pv([-198,cash-4,cash,cash+22+15],.10),27.60)
    check('R2 M05 delay',pv([0,0,0,22,-22],.10),1.50)
    check('R2 M06 sigma %',100*sqrt(2*.12**2*1.25),18.97)
    check('R2 M06 return %',.6*11.4+.4*5.4,9)
    check('R2 M07 WACC %',.6*12+.4*4*.75,8.4)
    check('R2 M07 accept error',pv([-100,108],.07),.93)
    check('R2 M07 true NPV',pv([-100,108],.084),-.37)
    ev=pv([0,30,42+43.26/.07],.1)
    check('R2 M08 EV',ev,572.73)
    check('R2 M08 TV share %',100*(1-pv([0,30,42],.1)/ev),89.18)
    check('R2 M08 DCF per share',(ev-110)/25,18.51)
    check('R2 M08 EBITDA multiple',ev/75,7.64)
    check('R2 M08 relative per share',(8*75-110)/25,19.60)

    def replace(s):
        cash=s-(s-130+20)*.25
        return pv([-220,cash,cash+30],.1)
    check('R3 M05 NPV',replace(125),15.23)
    check('R3 M05 threshold',replace(113.30),0)
    check('R3 M05 sensitivity',replace(110),-4.30)
    def equal_sigma(m,s,c,n):
        return 100*sqrt(m*m+(n*s*s+n*(n-1)*s*s*c)/(n*n))
    check('R3 M06 n=1',equal_sigma(.15,.30,0,1),33.54)
    check('R3 M06 n=100',equal_sigma(.15,.30,0,100),15.30)
    check('R3 M06 limit',equal_sigma(.15,.30,.2,10**9),20.12)
    re=.04+1000/812.5*.06
    check('R3 M07 equity',92.5/re,812.50)
    check('R3 M07 operating EV',100/((re*812.5+.03*250)/1062.5),1062.50)
    check('R3 M07 APV',1000+pv([0,2.5,1.5,.5],.04),1004.24)
    for R,vals in [(.12,[1071.43,1200]),(.09,[1000,1000]),(.06,[857.14,600])]:
        for g,ans in zip([.02,.04],vals):
            # Explicit 1000-year discount sum. No perpetuity formula here.
            cf=[90*(1-g/R)*(1+g)**i for i in range(1000)]
            check(f'R3 M08 {R} {g}',pv([0]+cf,.09),ans)
    g=.26/(14-1/.12)
    check('R3 M08 growth %',100*g,4.59)
    check('R3 M08 reinvestment %',100*g/.12,38.24)

    # Main and retest questions
    check('R2-M05-01',pv([-106,60,79],.1),13.83)
    check('R2-M05-02',pv([-126,65.25,71.25],.1),-7.80)
    check('R2-M06-01',sqrt(6**2+8**2),10)
    check('R2-M06-02',3+.7*30*.6/15*5,7.2)
    check('R2-M07-01',.8*(2+6*1.2)+.2*5*.8,8.16)
    check('R2-M07-02',(.7*12+.3*4.5)-(.5*12+.5*4.5),1.50)
    check('R2-M08-01',pv([0,38,41+41*1.02/.06],.08),667.90)
    check('R2-M08-02',65*7+20-100-15,30*12)
    check('R3-M05-01',pv([-100,25,82.5],.1),-9.09)
    check('R3-M05-01 tax timing',pv([0,6.25,-6.25],.1),.52)
    check('R3-M05-02',pv([-124,115.2*.75+50],.1),0)
    check('R3-M06-01',equal_sigma(.16,.24,.1,36),18.11)
    check('R3-M06-01 limit',equal_sigma(.16,.24,.1,10**9),17.71)
    def sharpe(x):
        return (.06+.02*x)/sqrt(.04+.02*x+.03*x*x)
    check('R3-M06-02',(sharpe(1e-6)-sharpe(-1e-6))/2e-6,.025,1e-8)
    check('R3-M07-01',20-pv([0,.6,.3],.03),19.13)
    check('R3-M07-02',(.9*1.8+.3*.2)-.3,1.38)
    check('R3-M08-01',60*(1-.02/.05)/(.08-.02),600)
    check('R3-M08-02',(1-.04/.1)/(.08-.04),15)
    check('R3-M08-02 limit',(1-.02/.1)/(.08-.02),13.33)
    print(f'M05–M08: {n} numerical checks passed')

if __name__=='__main__':
    verify()
