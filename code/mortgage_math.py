#!/usr/bin/env python3
"""Mortgage math for The "Pro Enough" First-Time Home Buyer's Guide.

Standard library only. Run:  python3 mortgage_math.py
Every number is an EXAMPLE. Plug in today's rate, your real tax bill,
your real insurance quote. Not financial advice.
"""


def monthly_payment(principal, annual_rate, years):
    """Principal + interest (P&I) for a fixed-rate, fully amortizing loan."""
    r = annual_rate / 12
    n = years * 12
    if r == 0:
        return principal / n
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)


def amortize(principal, annual_rate, years):
    """Yield (month, payment, interest, principal_paid, balance) for each month."""
    pay = monthly_payment(principal, annual_rate, years)
    bal = principal
    for m in range(1, years * 12 + 1):
        interest = bal * annual_rate / 12
        princ = pay - interest
        bal -= princ
        yield m, pay, interest, princ, max(bal, 0.0)


def pmi_drop_month(principal, annual_rate, years, home_value, ltv=0.80):
    """First month the scheduled balance reaches `ltv` of ORIGINAL value."""
    for m, _, _, _, bal in amortize(principal, annual_rate, years):
        if bal <= ltv * home_value:
            return m
    return None


def max_price(gross_monthly, other_debts, rate, years=30, down_pct=0.10,
              tax_rate=0.011, insurance_mo=160, pmi_rate=0.005, hoa_mo=0,
              back_dti=0.36):
    """Highest price whose full housing payment keeps back-end DTI <= back_dti."""
    lo, hi = 0.0, 5_000_000.0
    for _ in range(60):                       # binary search on price
        price = (lo + hi) / 2
        loan = price * (1 - down_pct)
        pay = (monthly_payment(loan, rate, years) + price * tax_rate / 12
               + insurance_mo + hoa_mo + (loan * pmi_rate / 12 if down_pct < 0.20 else 0))
        if (pay + other_debts) / gross_monthly <= back_dti:
            lo = price
        else:
            hi = price
    return lo


if __name__ == "__main__":
    price, down, rate, years = 425_000, 42_500, 0.07, 30
    loan = price - down
    pi = monthly_payment(loan, rate, years)
    taxes = price * 0.011 / 12          # example: 1.1% of price per year
    insurance = 160                     # example homeowner's insurance quote
    pmi = loan * 0.005 / 12             # example PMI: 0.5% of loan per year
    piti = pi + taxes + insurance + pmi
    print(f"Loan amount:            ${loan:>10,.0f}")
    print(f"Principal + interest:   ${pi:>10,.2f}")
    print(f"Property tax (est.):    ${taxes:>10,.2f}")
    print(f"Insurance (est.):       ${insurance:>10,.2f}")
    print(f"PMI (est.):             ${pmi:>10,.2f}")
    print(f"Total monthly (PITI+MI):${piti:>10,.2f}")
    gross, debts = 11_000, 650
    print(f"Front-end DTI:          {piti / gross:>10.1%}")
    print(f"Back-end DTI:           {(piti + debts) / gross:>10.1%}")
    total_interest = pi * years * 12 - loan
    print(f"Interest over 30 years: ${total_interest:>10,.0f}")
    print()
    print("Year  Interest paid  Principal paid  Balance at year end")
    yi = yp = 0.0
    for m, _, i, p, bal in amortize(loan, rate, years):
        yi += i
        yp += p
        if m % 12 == 0:
            y = m // 12
            if y in (1, 2, 5, 10, 15, 20, 25, 30):
                print(f"{y:>4}  ${yi:>12,.0f}  ${yp:>13,.0f}  ${bal:>18,.0f}")
            yi = yp = 0.0
    m80 = pmi_drop_month(loan, rate, years, price, 0.80)
    m78 = pmi_drop_month(loan, rate, years, price, 0.78)
    print()
    print(f"Balance hits 80% of original value in month {m80} (year {m80/12:.1f}): you can ask to cancel PMI")
    print(f"Balance hits 78% of original value in month {m78} (year {m78/12:.1f}): PMI ends automatically")
    print()
    print("15-year vs 30-year on the same loan (15-year rate assumed 0.6 points lower):")
    for yrs, r in ((30, 0.07), (15, 0.064)):
        p = monthly_payment(loan, r, yrs)
        print(f"  {yrs}-yr at {r:.2%}: ${p:,.2f}/mo, total interest ${p*yrs*12 - loan:,.0f}")
    print()
    print("Max price at 36% back-end DTI, 10% down, by example rate:")
    for r in (0.06, 0.065, 0.07, 0.075):
        print(f"  {r:.2%}: ${max_price(gross, debts, r):,.0f}")


def scenario_final():
    """Part 5: Priya and Sam's final numbers after the appraisal renegotiation."""
    price, appraisal, ltv, rate = 420_000, 418_000, 0.90, 0.07
    loan = min(price, appraisal) * ltv          # lenders use the LOWER of the two
    down = price - loan
    pi = monthly_payment(loan, rate, 30)
    taxes = price * 0.011 / 12
    pmi = loan * 0.005 / 12
    total = pi + taxes + 160 + pmi
    print(f"Final loan ${loan:,.0f}, down payment ${down:,.0f}")
    print(f"P&I ${pi:,.2f}; all-in with tax, insurance, PMI ${total:,.2f}")
    print(f"Back-end DTI {(total + 650) / 11_000:.1%}")


if __name__ == "__main__":
    print()
    scenario_final()
