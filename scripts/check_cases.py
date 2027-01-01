"""Independent checks for selected issues found in review."""
from math import isclose


def check(actual, target, tol=0.005):
    if not isclose(actual, target, abs_tol=tol, rel_tol=0):
        raise ValueError((actual, target))


def verify():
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
    print("Review checks passed.")


if __name__ == "__main__":
    verify()
