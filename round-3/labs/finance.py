"""Reproduce the two practice papers, then stress the assumptions. Python 3."""
from math import isclose
from argparse import ArgumentParser


def value(flows, rate):
    if rate <= -1:
        raise ValueError("rate must exceed -100%")
    # Roll back one period at a time.
    v = 0
    for cf in reversed(flows):
        v = cf + v / (1 + rate)
    return v


def cold_chain(ebitda, wc=30):
    operating = (ebitda - 100) * .75 + 100
    return [-300-wc, operating, operating, operating+30+wc]


def threshold(rate):
    low, high = -1e5, 1e5
    for _ in range(80):
        middle = (low + high) / 2
        if value(cold_chain(middle), rate) > 0:
            high = middle
        else:
            low = middle
    return (low + high) / 2


def perpetuity(cf1, r, g):
    if not r > g:
        raise ValueError("Non-convergent growth assumption")
    return cf1 / (r - g)


def check():
    def same(x, target):
        if not isclose(x, target, abs_tol=0.005):
            raise ArithmeticError((x, target))
    same(value(cold_chain(140), .09), 45.40)
    same(value(cold_chain(120), .09), 7.43)
    same(threshold(.09), 116.09)
    same(value(cold_chain(140, 0), .09), 52.23)
    same(value([0, 5, 105], .06), 98.17)
    same(perpetuity(2.08, .09, .04), 41.60)
    same(value([-200, 236], .1), 14.55)
    same(value([-50, 65], .1), 9.09)
    same(value([-150,171], .14), 0)
    for r, p in [(.09,20), (.08,25.33)]:
        same((perpetuity(48,r,.03)-240+40)/30, p)
    same(400/(50-100/12.5), 9.52)
    same(((100/98)**(365/30)-1)*100, 27.86)
    same(value([0,1.25,1.25],.05), 2.32)
    same(118254-9447-94949-15234, -1376)
    apv = value(cold_chain(140),.10)+value([0,1.875,1.25,.625],.05)-2
    same(apv,39.83)
    same(apv-value([0,27,27,27],.1),-27.32)
    same(apv/value([0,.75,.75,.75],.1),21.35)
    same(value([-90,40,40,40],.10),9.47)
    same(value([-90,32,32,32],.10),-10.42)
    # M13 state replication and put-call parity
    for s, up, down, k, R in [(100,140,80,100,1.04),(50,70,40,55,1.1),(80,100,60,85,1.05)]:
        q = (s*R-down)/(up-down)
        cu, cd = max(up-k,0), max(down-k,0)
        delta = (cu-cd)/(up-down)
        call = s*delta+(cd-down*delta)/R
        put = (q*max(k-up,0)+(1-q)*max(k-down,0))/R
        same(call, (q*cu+(1-q)*cd)/R)
        same(call-put, s-k/R)
    same(75/(1.1**2)-15,46.98)
    same(value([0]+[7.5]*5,.10),28.43)
    for sy in [0,30,60]:
        buyer = (780+sy)*60/81-600
        seller = (780+sy)*21/81-180
        same(buyer+seller,sy)
    same(840*60/81-600,22.22)
    same(500/.68-700,35.2941)
    same(320-440*40/56,5.71)
    same(.4*60/1.05-8-6/1.05,9.14)
    same((.4*30/1.05-8),3.43)
    same(4/.08/1.08-6-38,2.30)
    same(75/1.1**2-15-45,1.98)
    try:
        perpetuity(10,.05,.05)
    except ValueError:
        return
    raise ArithmeticError("growth guard failed")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--ebitda", type=float, default=140)
    args = parser.parse_args()
    check()
    print("Cross-checks passed. RMB million. Rows are scenarios, not forecasts.")
    print(" WACC    NPV   break-even EBITDA")
    for rate in (.07, .09, .11, .13):
        print(f"{rate:5.1%} {value(cold_chain(args.ebitda),rate):7.2f} {threshold(rate):10.2f}")
