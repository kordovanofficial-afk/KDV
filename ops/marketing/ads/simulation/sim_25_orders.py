# Scenario simulation: what gets Kordovan to 25 online orders/day. Inputs = our own Nov 15-28 data.
# 14d actuals: sessions 11,760 (CVR 0.89%), orders 110 (7.9/day), Meta spend 81,600 (5,830/day), Meta link clicks 4,964,
# social-referred Shopify orders 55 (AOV ~2,827), search+direct/other 54 (3.9/day). Checkout reached 311, completed 105.
S0=5830; CPC0=81600/4964; CVR_PAID0=55/4964; NONPAID0=54/14; AOV0=155500/55
GM=0.45; CANCEL=0.15
def day(spend,m_cvr=1.0,aov=AOV0,e=0.25,seo=1.0):
    cpc=CPC0*(spend/S0)**e                   # cost per click rises with scale (ASSUMPTION e)
    paid=spend/cpc*CVR_PAID0*m_cvr           # paid orders/day
    nonpaid=NONPAID0*m_cvr*seo               # organic/direct orders/day (also lifted by CVR)
    total=paid+nonpaid
    cpa=spend/paid if paid else 0
    gp=paid*aov*(1-CANCEL)*GM               # paid-order gross profit after cancels
    return total,paid,cpa,gp-spend
def need(target,**k):
    lo,hi=1000,400000
    for _ in range(60):
        mid=(lo+hi)/2
        if day(mid,**k)[0]<target: lo=mid
        else: hi=mid
    return hi
print("Baseline check (spend 5,830): total %.1f/day paid %.1f CPA %.0f"%day(5830)[:3])
cases={"A: as today (no CRO)":dict(m_cvr=1.0,aov=AOV0),
       "B: CRO wave 0+1 (+30% CVR), AOV 3,200":dict(m_cvr=1.3,aov=3200),
       "C: strong CRO (+60% CVR), AOV 3,600":dict(m_cvr=1.6,aov=3600),
       "D: best (+100% CVR), AOV 4,000":dict(m_cvr=2.0,aov=4000)}
for e in (0.15,0.25,0.40):
    print("\n== cost-per-click scale elasticity e=%.2f =="%e)
    for n,k in cases.items():
        k2=dict(k,e=e); s=need(25,**k2); t,p,c,pr=day(s,**k2)
        print("%-38s spend for 25/day: Rs %7.0f | paid %.1f | CPA %5.0f | ad-profit/day %7.0f"%(n,s,p,c,pr))
print("\n== orders/day by budget (e=0.25) ==")
print("budget    A      B      C      D")
for s in (5000,8000,12000,20000,30000,40000):
    print("%6d "%s+" ".join("%5.1f "%day(s,**dict(k,e=0.25))[0] for k in cases.values()))
print("\n== CPA by budget (e=0.25) ==")
for s in (5000,8000,12000,20000,30000,40000):
    print("%6d "%s+" ".join("%5.0f "%day(s,**dict(k,e=0.25))[2] for k in cases.values()))
