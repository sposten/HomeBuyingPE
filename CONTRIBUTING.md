# Contributing to The "Pro Enough" First-Time Home Buyer's Guide

Thanks for helping make this guide better! It's written for everyday first-time home buyers, so every fix you send helps someone navigate the biggest purchase of their life.

## The quickest ways to help

- **Spotted a mistake but don't want to edit?** [Open an issue](../../issues/new/choose) and pick **Fact check**, **Typo or broken example**, or **Suggestion**. Quote the section number and the sentence.
- **Want to fix it yourself?** Send a pull request (below). Small, focused PRs get merged fastest.

## How to send a pull request

1. **Fork** this repository (the **Fork** button at the top right), or click the pencil icon on `pro-enough-first-home-buyer-guide.md` to edit it right in your browser; GitHub makes the fork for you.
2. **Edit only `pro-enough-first-home-buyer-guide.md`.** The `.html` and `.pdf` are generated from it, and the maintainer rebuilds them after merging, so please don't edit or commit them.
3. **One topic per PR.** "Fix the worked example in §12" is easy to review; "assorted changes" isn't.
4. **Explain the why** in the PR description. For a factual correction, link a source (official docs, a spec, a release note).
5. Open the pull request against `main`. The maintainer reviews every change; nothing reaches `main` without a pull request.

## What makes a great change

- **Accuracy first.** Numbers, rules and deadlines must match current official sources. Link one in your PR (CFPB, HUD, FHFA, Fannie Mae or Freddie Mac, VA, USDA, FEMA, EPA, IRS, FTC, FBI IC3…). If you change the code in `code/`, run it and paste the output.
- **Keep the voice.** Friendly, practical, zero gatekeeping, a little playful. Plain-English explanations beat jargon.
- **Keep the structure.** One `#` title; `## Part N:` and `## Appendix X:` headings; sections numbered `### N.` straight through the guide. If you add a term, add it to the glossary (Appendix B) too.
- **Original words only.** Don't paste text from books, docs or blogs. Paraphrase in your own words and link the source in the PR.
- **Placeholder data only:** fictional people, addresses and numbers, `example.com`, `555-0100` phone numbers, obviously fake account numbers. Never real personal data. No recommendations of specific lenders, agents or products.

Markdown features you can use: tables, fenced code with a language tag, callouts (`> [!TIP]`, `> [!NOTE]`, `> [!CAUTION]`, `> [!WARNING]`), `> **Try It Yourself (N mins):**` exercise boxes, and ` ```mermaid ` diagrams.

## License of contributions

This guide is licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). By submitting a pull request you agree that your contribution is licensed under CC BY-SA 4.0 as part of the guide, and that you have the right to contribute it.

## Code of conduct

Be kind and assume good intent. Critique the text, not the person. The maintainer may close or lock discussions that aren't respectful.

The latest edition of every guide in the series is at [proenough.com/guides](https://proenough.com/guides/).
