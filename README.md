# HomeBuyingPE — The "Pro Enough" First-Time Home Buyer's Guide

A friendly, practical, zero-gatekeeping guide to buying your first home in the US, from "can we afford it?" to keys in hand, with printable checklists and a house-evaluation scorecard for every phase.

## Files in This Repository

- **[`pro-enough-first-home-buyer-guide.md`](pro-enough-first-home-buyer-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, checklists and exercises).
- **[`pro-enough-first-home-buyer-guide.html`](pro-enough-first-home-buyer-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-first-home-buyer-guide.pdf`](pro-enough-first-home-buyer-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.
- **[`code/mortgage_math.py`](code/mortgage_math.py)** — A standard-library Python script for payments, DTI, amortization, PMI cancellation timing, 15- vs. 30-year comparisons and maximum price by rate.

## What's Inside

1. **Part 1: Should You Buy, and Are You Ready?** — Why a home is different (and a 90-second history of the American mortgage), rent vs. buy with real break-even math, the players and the journey, fair housing and free help, credit reports and the scores lenders use in 2026 (Classic FICO, VantageScore 4.0), debt-to-income, down payments and gift letters, PITI and the true cost of owning, closing costs, reserves and the document pile.
2. **Part 2: Mortgages Without the Mystery** — Amortization, fixed vs. ARM, 15 vs. 30 years, rate vs. APR, points and rate locks, PMI/MIP and how they end, conventional, FHA, VA and USDA loans with the 2027 loan limits, first-time buyer and down payment assistance programs, pre-approval, shopping lenders and reading a Loan Estimate, and a do-it-yourself amortization script.
3. **Part 3: Finding the Right House** — Buyer agreements after the 2024 NAR settlement, house types and HOA documents, location, flood zones and insurance risk, the big-ticket systems, radon, lead and other hazards, and touring with a scorecard.
4. **Part 4: From Offer to Keys** — Offers and contingencies, earnest money and multiple offers, inspections (general and specialist), appraisals and appraisal gaps, title, escrow and homeowner's insurance, wire fraud, and closing week.
5. **Part 5: Priya and Sam Buy Their First Home** — A seven-section running scenario with real (fictional) numbers: affordability, three Loan Estimates, a lost bidding war, the offer, a sewer-line inspection surprise, a low appraisal, a phishing attempt and closing day.
6. **Part 6: Owning It, and When Things Go Sideways** — The first 90 days, taxes, records and basis, maintenance, refinancing and hardship options, and "The deal is wobbling": a troubleshooting playbook.
7. **Appendix A:** Printable checklists (12 months out, 3 months out, house hunting, the offer, under contract, closing week, first 90 days), a house-evaluation scorecard, and key numbers and formulas.
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (official tools, books, house-systems resources, communities and sibling guides).

> Not financial, legal or tax advice. Rates, loan limits, programs and tax rules change; verify every number with the official source.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-first-home-buyer-guide.md
```

Regenerate the figures with `uv run --no-project --with numpy --with matplotlib python figures/make_figures.py`, and run the mortgage script with `python3 code/mortgage_math.py` (standard library only).

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-first-home-buyer-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
