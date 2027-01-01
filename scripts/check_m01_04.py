"""公司金融 M01–M04。以三表勾稽、逐期折现、数值求根及有限差分复算书中部分数据。"""
from math import isclose

checks = 0


def check(name, value, reference, digits=2):
    global checks
    if not isclose(value, reference, rel_tol=0, abs_tol=0.5*10**(-digits)+1e-10):
        raise ValueError(f"{name}: {value} vs {reference}")
    checks += 1


def pv(rate, *values):
    """第一项是 t=0 收付，年度与半年度不可混用。"""
    return sum(cf/(1+rate)**t for t, cf in enumerate(values))


def irr(*values):
    """仅用于本组先支后收、根在 [0, 1] 中的案例。"""
    lo, hi = 0, 1
    if pv(lo, *values) < 0 or pv(hi, *values) > 0:
        raise ValueError("未夹住根")
    for _ in range(70):
        mid = (lo+hi)/2
        if pv(mid, *values) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def eac(cost, maintenance, life):
    """按六年共同期限手动重置设备，并折算年付。"""
    outlays = [maintenance if t else 0 for t in range(7)]
    for t in range(0, 6, life):
        outlays[t] += cost
    return pv(.1, *outlays)/pv(.1, 0, *([1]*6))


def value_split(face, low, high):
    debt = (min(low, face)+min(high, face))/2
    equity = (max(low-face, 0)+max(high-face, 0))/2
    check("债权与股权合计", debt+equity, (low+high)/2)
    return equity


def verify():
    # M01
    cash_flow = 160-20-(100+5-4)-20-4-6
    check("批发商直接法与间接法", cash_flow, 20+10-20-5+4)
    cash = 20+cash_flow-25+15-5
    check("期末资产与负债权益", cash+50+15+95, 14+55+105)
    check("R2 出版商", 36+8-12+3-5-28+6-4, 4)
    check("R2 零售商", 200+9-(110+7-2)-30, 48+12+9-7+2)
    check("R3 机器", 100+(8-10)/1.1, 108/1.1)
    check("R3 旧债下追加投资", value_split(80, 46, 166)-value_split(80, 30, 150)-12, -4)
    check("R3 风险转移", value_split(60, 20, 120)-value_split(60, 75, 75), 15)
    check("R3 剩余收益", 200+(-2+231-210)/1.1, (8+231)/1.1)
    # M02
    for offset, answer in [(0, 64.37), (1, 63.73), (4, 61.86)]:
        check(f"24 期首笔偏移 {offset}", pv(.01, *([0]*offset+[3]*24)), answer)
    check("R2 八期季度付款", pv(.02, 0, *([5]*8)), 36.63)
    check("R2 递延", pv(.05, 0, 0, 0, 3, 3, 3, 3), 9.6488, 4)
    check("R2 递延提前", pv(.05, 0, 0, 3, 3, 3, 3), 10.1313, 4)
    check("R3 实际租金", pv(1.07/1.03-1, 0, *([10/1.03]*5)), 43.36)
    check("R3 远期合约复制", 10/1.03+110/1.05**2, 109.48)
    check("R3 利率等于增长率", pv(.04, 0, *[5.2*1.04**i for i in range(6)]), 30)
    # M03
    check("半年债", pv(.04, 0, 30, 30, 30, 1030), 963.70)
    check("R2 半年债", pv(.03, 0, 40, 40, 40, 40, 40, 1040), 1054.17)
    for k, g, second, expected in [(.10, .04, 2.4, 38.18), (.12, .05, 3, 40.05)]:
        check("两阶段股利逐项折现", pv(k, 0, 2, *[second*(1+g)**t for t in range(600)]), expected)
    for coupon, ref in [(5, 1.85941), (8, 1.78326)]:
        rate, h = coupon/100, 1e-6
        flows = (0, coupon, 100+coupon)
        derivative = (pv(rate+h, *flows)-pv(rate-h, *flows))/(2*h)
        check("久期有限差分", -derivative/100, ref, 5)
    check("R3 增长机会", 2.5/.08-5/.12, -10.42)
    # M04
    for flows, answer in [((-100, 40, 90), 16.95), ((-160, 100, 100), 16.26),
                          ((-60, 60, 10), 14.55), ((-80, 45, 50), 12.04)]:
        check("IRR 百分数", irr(*flows)*100, answer)
    check("展览增量", pv(.12, -90, 104), 2.86)
    for flows, roots in [((-100, 230, -132), (.10, .20)), ((-100, 250, -154), (.10, .40))]:
        for rate in roots:
            check("多重根", pv(rate, *flows), 0, 9)
    for cost, maintenance, life, expected in [(120, 15, 2, 84.14), (165, 14, 3, 80.35),
                                             (80, 10, 2, 56.10), (120, 5, 3, 53.25)]:
        check("重复购买等额年成本", eac(cost, maintenance, life), expected)
    check("两年转售临界值", pv(.10, 80, 10, 10), pv(.10, 120, 5, 5-37.9))
    print(f"M01–M04: {checks} checks passed")


if __name__ == "__main__":
    verify()
