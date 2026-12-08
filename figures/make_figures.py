#!/usr/bin/env python3
"""Figures for The "Pro Enough" First-Time Home Buyer's Guide.

Run from the repo root (sandbox off):
  uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
All numbers are the guide's fictional examples, not market data.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from mortgage_math import monthly_payment, amortize, max_price  # noqa: E402

BLUE, RED, GREEN, INK = "#2563eb", "#dc2626", "#16a34a", "#0f172a"
AMBER, GRAY, PURPLE = "#d97706", "#94a3b8", "#7c3aed"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "font.family": "sans-serif", "figure.facecolor": "white",
})
money = matplotlib.ticker.FuncFormatter(lambda v, _: f"${v/1000:,.0f}k")


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, format="svg")
    plt.close(fig)
    print("wrote", name)


def fig_rent_vs_buy():
    """Net cost of buying (if you sold at year N) vs cumulative rent."""
    price, down, rate = 425_000, 42_500, 0.07
    loan = price - down
    rent0, rent_growth, appr, opp = 2_150, 0.03, 0.03, 0.04
    buy_close, sell_cost, maint = 0.03 * price, 0.07, 0.015
    yrs = np.arange(1, 11)
    rent_cum, buy_net = [], []
    sched = list(amortize(loan, rate, 30))
    for y in yrs:
        rent_cum.append(sum(rent0 * 12 * (1 + rent_growth) ** k for k in range(y)))
        interest = sum(r[2] for r in sched[: y * 12])
        bal = sched[y * 12 - 1][4]
        value = price * (1 + appr) ** y
        carry = sum(price * (1 + appr) ** k * (0.011 + maint) + 160 * 12 for k in range(y))
        pmi = loan * 0.005 * y
        lost_return = down * ((1 + opp) ** y - 1)
        equity_gain = value * (1 - sell_cost) - bal - down   # what selling gives back beyond down payment
        buy_net.append(buy_close + interest + carry + pmi + lost_return - equity_gain
                       + (price - down - loan))
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.plot(yrs, rent_cum, color=BLUE, lw=2.5, marker="o", label="Renting: total rent paid")
    ax.plot(yrs, buy_net, color=RED, lw=2.5, marker="s", label="Buying: net cost if you sell that year")
    cross = next((y for y, r, b in zip(yrs, rent_cum, buy_net) if b < r), None)
    if cross:
        ax.axvline(cross, color=GRAY, ls="--")
        ax.text(cross - 0.15, 40_000, f"break-even\n~year {cross}", color=INK, ha="right")
    ax.set_xlabel("Years in the home")
    ax.set_ylabel("Money you don't get back")
    ax.yaxis.set_major_formatter(money)
    ax.legend(frameon=False, loc="upper left")
    save(fig, "fig01_rent_vs_buy.svg")
    return cross


def fig_cost_stack():
    parts = [("Principal + interest", 2503, BLUE), ("Property tax", 385, PURPLE),
             ("Insurance", 160, GREEN), ("PMI", 157, AMBER),
             ("Maintenance (1.5%/yr)", 525, RED), ("Extra utilities", 150, GRAY)]
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    for col, n in ((0, 4), (1, 6)):
        bottom = 0
        for label, v, c in parts[:n]:
            ax.bar(col, v, bottom=bottom, color=c, width=0.55,
                   label=label if col == 1 else None, edgecolor="white")
            if v > 140:
                ax.text(col, bottom + v / 2, f"${v:,}", ha="center", va="center",
                        color="white", fontsize=10)
            bottom += v
        ax.text(col, bottom + 60, f"${bottom:,}/mo", ha="center", color=INK, fontweight="bold")
    ax.set_xticks([0, 1], ["What the lender counts\n(PITI + MI)", "What you actually spend"])
    ax.set_ylim(0, 4300)
    ax.set_ylabel("Dollars per month")
    ax.legend(frameon=False, fontsize=9, loc="center left", bbox_to_anchor=(1.0, 0.5))
    save(fig, "fig02_monthly_cost_stack.svg")


def fig_amortization():
    loan, rate = 382_500, 0.07
    yi, yp = np.zeros(30), np.zeros(30)
    for m, _, i, p, _ in amortize(loan, rate, 30):
        yi[(m - 1) // 12] += i
        yp[(m - 1) // 12] += p
    yrs = np.arange(1, 31)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.bar(yrs, yi, color=RED, label="Interest")
    ax.bar(yrs, yp, bottom=yi, color=BLUE, label="Principal")
    ax.set_xlabel("Year of the loan")
    ax.set_ylabel("Paid that year")
    ax.yaxis.set_major_formatter(money)
    ax.legend(frameon=False, loc="upper center", ncol=2)
    ax.set_ylim(0, 36_000)
    save(fig, "fig03_amortization.svg")


def fig_pmi():
    loan, rate, price = 382_500, 0.07, 425_000
    m = [r[0] for r in amortize(loan, rate, 30)]
    ltv = [r[4] / price * 100 for r in amortize(loan, rate, 30)]
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    ax.plot(np.array(m) / 12, ltv, color=BLUE, lw=2.5, label="Scheduled balance as % of original value")
    for lvl, c, txt in ((80, GREEN, "80%: you may ask to cancel PMI"), (78, RED, "78%: PMI must end automatically")):
        ax.axhline(lvl, color=c, ls="--", lw=1.5)
        x = next(mm for mm, l in zip(m, ltv) if l <= lvl) / 12
        ax.plot(x, lvl, "o", color=c)
        ax.text(x + 0.6, lvl + (1.2 if lvl == 80 else -3.6), f"{txt} (year {x:.1f})", color=c, fontsize=10)
    ax.set_xlim(0, 15)
    ax.set_ylim(60, 92)
    ax.set_xlabel("Years since closing (no extra payments, no appreciation)")
    ax.set_ylabel("Loan-to-value (%)")
    save(fig, "fig04_pmi_ltv.svg")


def fig_15_vs_30():
    loan = 382_500
    rows = [("30-year at 7.00%", 30, 0.07, BLUE), ("15-year at 6.40%", 15, 0.064, GREEN)]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.2))
    for i, (lab, y, r, c) in enumerate(rows):
        p = monthly_payment(loan, r, y)
        a1.bar(i, p, color=c)
        a1.text(i, p + 60, f"${p:,.0f}", ha="center")
        ti = p * y * 12 - loan
        a2.bar(i, ti, color=c)
        a2.text(i, ti + 8000, f"${ti/1000:,.0f}k", ha="center")
    for a, t in ((a1, "Monthly P&I"), (a2, "Total interest paid")):
        a.set_xticks([0, 1], ["30-year", "15-year"])
        a.set_title(t, fontsize=11, color=INK)
    a1.set_ylim(0, 4000)
    a2.set_ylim(0, 620_000)
    a2.yaxis.set_major_formatter(money)
    save(fig, "fig05_15_vs_30.svg")


def fig_lifespans():
    # Rough planning ranges in years; real life varies with climate, quality and care.
    items = [("Asphalt shingle roof", 15, 30), ("Furnace (gas)", 15, 25),
             ("Central AC / heat pump", 10, 20), ("Tank water heater", 8, 15),
             ("Tankless water heater", 15, 25), ("Electrical panel", 25, 40),
             ("Exterior paint", 5, 12), ("Deck (wood)", 10, 25),
             ("Kitchen appliances", 8, 15)]
    fig, ax = plt.subplots(figsize=(6.5, 3.7))
    for i, (n, lo, hi) in enumerate(items):
        ax.barh(i, hi - lo, left=lo, color=BLUE, height=0.55)
        ax.text(hi + 0.6, i, f"{lo}-{hi}", va="center", fontsize=9.5)
    ax.set_yticks(range(len(items)), [n for n, _, _ in items])
    ax.invert_yaxis()
    ax.set_xlim(0, 46)
    ax.set_xlabel("Typical service life, years (rough planning ranges)")
    save(fig, "fig06_system_lifespans.svg")


def fig_cash_to_close():
    steps = [("Down payment", 43_800), ("Closing costs\n+ prepaids", 12_400),
             ("Seller credit", -6_000), ("Earnest money\n(already paid)", -8_500)]
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    run = 0
    for i, (lab, v) in enumerate(steps):
        c = BLUE if v > 0 else GREEN
        ax.bar(i, v, bottom=run if v > 0 else run + v, color=c, width=0.6)
        ax.text(i, max(run, run + v) + 900, f"{'+' if v > 0 else '-'}${abs(v):,}", ha="center", fontsize=10)
        run += v
    ax.bar(len(steps), run, color=INK, width=0.6)
    ax.text(len(steps), run + 900, f"${run:,}", ha="center", fontweight="bold")
    ax.set_xticks(range(len(steps) + 1), [s for s, _ in steps] + ["Wire on\nclosing day"], fontsize=9.5)
    ax.yaxis.set_major_formatter(money)
    ax.set_ylim(0, 62_000)
    save(fig, "fig07_cash_to_close.svg")
    return run


def fig_appraisal_gap():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    labels = ["Contract price\n(original)", "Appraised\nvalue", "Renegotiated\nprice"]
    vals = [425_000, 418_000, 420_000]
    cols = [GRAY, RED, BLUE]
    ax.bar(range(3), vals, color=cols, width=0.55)
    for i, v in enumerate(vals):
        ax.text(i, v + 1200, f"${v:,}", ha="center")
    ax.set_ylim(400_000, 432_000)
    ax.set_xticks(range(3), labels)
    ax.yaxis.set_major_formatter(money)
    ax.annotate("", xy=(1, 418_000), xytext=(1, 425_000),
                arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text(1.08, 421_000, "$7,000\ngap", fontsize=10)
    ax.axhline(425_000, color=GRAY, ls=":", lw=1)
    save(fig, "fig08_appraisal_gap.svg")


def fig_rate_sensitivity():
    rates = np.arange(0.055, 0.0801, 0.0025)
    prices = [max_price(11_000, 650, r) for r in rates]
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(rates * 100, prices, color=BLUE, lw=2.5, marker="o")
    ax.set_xlabel("Example 30-year fixed rate (%)")
    ax.set_ylabel("Max price at 36% DTI")
    ax.yaxis.set_major_formatter(money)
    ax.grid(alpha=0.3)
    save(fig, "fig09_rate_sensitivity.svg")


if __name__ == "__main__":
    print("break-even year:", fig_rent_vs_buy())
    fig_cost_stack()
    fig_amortization()
    fig_pmi()
    fig_15_vs_30()
    fig_lifespans()
    print("cash to close:", fig_cash_to_close())
    fig_appraisal_gap()
    fig_rate_sensitivity()
