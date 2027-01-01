"""Independent checks for the gym case and selected issues found in review."""
from math import isclose


def check(actual, target, tol=0.005):
    if not isclose(actual, target, abs_tol=tol, rel_tol=0):
        raise ValueError((actual, target))


def gym(q, discount=.10, price=120, rent=8):
    # Work in yuan. Roll the closing receipts back one period at a time.
    operating = 12*q*(price-40) - (20+2+rent)*10000
    tax = .25*(operating-200000)
    balance = 80000*.75 + 60000
    for _ in range(3):
        balance = (balance+operating-tax)/(1+discount)
    return (balance-660000)/10000


def verify():
    check(gym(600), 6.927874, 1e-6)
    check(gym(550), -2.024793, 1e-6)
    check(gym(550,.08), .48)
    check(gym(600,.08), 9.76)
    check(gym(561), -.0552, .00005)
    check(gym(562), .1238, .00005)
    check(next(q for q in range(901) if gym(q) >= 0), 562)
    check(600-gym(600)/(gym(600)-gym(599)),561.31)
    check(.6*gym(600)+.4*gym(550),3.35)
    check(-.4*gym(550),.81)
    check(-.4*gym(550)-.75,.06)
    check(-.4*gym(550)-1,-.19)
    shields = sum((30-10*t)*.08*.25/1.08**(1+t) for t in range(3))
    check(shields,1.057258,1e-6)
    check(gym(600,.11)+shields-.4,6.24)
    check(66+.4-30-34,2.4)
    check(sum(3/1.01**i for i in range(1,25)),63.73016,.00001)
    # Recover the financing rate from the competing cash price.
    lo,hi=0,.1
    for _ in range(70):
        rate=(lo+hi)/2
        balance=62
        for _ in range(24):
            balance=balance*(1+rate)-3
        if balance>0:
            hi=rate
        else:
            lo=rate
    check(rate*100,1.23253,.000005)
    check(rate*62,.76417,.000005)
    check(36-4,32)
    check(.8*.092+.2*.05*.8,.0816,1e-9)
    check(5*365/50,36.5)
    check(5*365/100,18.25)
    check((124*1.1-11-9-120*.25)/.75,115.20)
    check((92+200*.05*.8)/1000,.10,1e-10)
    check(190*(1-30/130)-150,-3.85)
    check((35+20-35-5)/2/1.1,6.82)
    check(60*60/81,44.44)
    print("Gym and review checks passed.")


if __name__ == "__main__":
    verify()
