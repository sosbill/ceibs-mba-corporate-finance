"""Recompute teaching examples from M09–M12. Python 3, no dependencies."""
from math import isclose

def verify():
    checks = []
    def test(label, actual, expected, tolerance=1e-6):
        if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
            raise AssertionError((label, actual, expected))
        checks.append(label)

    # M09. Present value of an amortizing loan, compared with its principal.
    debt = 120
    shield = cost = 0
    for t in range(1, 4):
        interest = .05 * debt
        shield += .25 * interest / 1.05**t
        cost += (40 + interest) / 1.05**t
        debt -= 40
    test("fair loan", cost, 120)
    test("tax shield", shield, 2.76752)
    pv = 0
    for cf in (100, 80, 60):
        pv = (pv + cf) / 1.1
    test("APV", pv + shield - 198, .560157, .000002)
    test("lost first shield", pv + shield - 198 - 1.5/1.05, -.87, .005)
    test("three-year shield", sum(2/1.05**i for i in (1,2,3)), 5.45, .005)
    test("MM II", (.11-.4*.05)/.6, .15)
    test("bullet loan", (2*1.05+2)/1.05**2-4, -.281, .0005)
    test("amortization", (1.2*1.08+.6)/1.08**2-1.4, .226, .0005)
    test("deferral", 1.8/1.08**2-1.4, .143, .0005)
    test("distress", .3*50+.6*140-(.3*40+.6*140), 3)
    # M10. Bookkeeping and conditional market values.
    test("issuer funds", 200*10-120-30, 1850)
    test("required shares", (2320+30)/9.4, 250)
    test("rights parity", 50*14-100, 40*(14+1))
    test("IPO", 300*8*.95-20, 2260)
    test("TERP", (3*14+6)/4, 12)
    for v,p,i,n,old in [(160,120,40,6,156.36),(80,120,40,6,95.64),
                        (160,80,40,6,140.60),(150,90,30,10,146.15),
                        (100,80,20,5,101.19),(60,80,20,5,68.81)]:
        test(f"issue {v}/{p}", v+n-i*(v-p)/(p+i+n), old, .005)
    # M11. Wealth conservation and payout.
    test("FCFE", 85+12-30+8+5-20, 60)
    test("equal payout", 1000*9.6+2400, 1000*12)
    test("repurchase", (900-180)/(150-30), 6)
    test("EPS after repurchase", (80-240*.02)/(100-20), .94)
    test("remaining value", (720-160)/100, 5.6)
    test("EPS accretion", (72-160*.03)/100, .672)
    test("retention", 3/(.12-.4*.08), 34.09, .005)
    test("growth", 2/(.1-.5*.06), 28.57, .005)
    # M12. Working capital, credit and peak draw.
    test("EAR 2/10 net 30", (100/98)**(365/20)-1, .4459, .00005)
    test("EAR 1/10 net 40", (100/99)**(365/30)-1, .1301, .00005)
    test("trade credit", 99*1.1**(30/365), 99.78, .005)
    test("CCC", 365*(600/7300+480/4380-250/3650), 45)
    test("credit sales", 116400/1.12**(60/365)-113600, 651.61, .005)
    test("volume", next(q for q in range(1500) if q*97/1.12**(60/365)>65*q+35600), 1179)
    test("NPV", 19000/1.08**(90/365)-18500, 142.84, .005)
    test("credit limit", 1-18500*1.08**(90/365)/20000, .0573, .00005)
    for receipt,end in [(100,0),(60,35)]:
        cash = 40
        draws = []
        for flow in (-70,-30,receipt,-20):
            cash += flow
            draws.append(max(0,15-cash))
        test(f"peak {receipt}", max(draws), 75)
        test(f"end {receipt}", draws[-1], end)
    print(f"M09–M12: {len(checks)} numerical checks passed.")
if __name__ == "__main__":
    verify()
