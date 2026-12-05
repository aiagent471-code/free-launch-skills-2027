---
name: pricing-digital-products
description: "Sets the price of a digital product (ebook, course, template kit, toolkit, bundle) from competitor evidence and buyer value, plans a launch-price ladder, compares platform fees (Gumroad, Payhip, Stan, own site) with a calculator script, and works out how many sales and visitors a monthly income goal needs. Use whenever someone asks what to charge, whether a price is too high or low, how to raise prices, which platform keeps more money, how many sales they need, or how much they can spend on ads per buyer."
---

# Pricing Digital Products

> Script paths below are relative to this skill's folder. In Claude Code and Cowork the folder is `${CLAUDE_SKILL_DIR}`, so run e.g. `python3 ${CLAUDE_SKILL_DIR}/scripts/<name>.py`.

Most creators underprice their first product because they price their own effort, not the buyer's outcome. A price is a positioning statement: it tells the buyer what kind of help this is. This skill sets a price the evidence supports, plans how it rises, and does the fee math with a script so no number is guessed.

## Before you start
1. Read `product-brief.md`: the offer sheet (format, contents, promise) and the demand report's competitor prices.
2. If missing, ask: format and contents, who buys, 3 competitor products with prices, the platform, and the monthly income goal.

## Workflow

```
Pricing
- [ ] 1. Build the price anchor table
- [ ] 2. Place the product in the band
- [ ] 3. Run the fee and goal math (script)
- [ ] 4. Plan the launch ladder
- [ ] 5. Decide PPP / currency / bundles
- [ ] 6. Write the pricing decision into the brief
```

### 1. Anchor table
List 5+ comparable products: name, format, price, demand signal (reviews, sales), what they include. Use the validation report or search. Note the median price and the price of the best-reviewed product.

### 2. Place the product
Start from the median, then adjust with the levers in `references/pricing-levers.md`:
- up for a narrower buyer, a toolkit (templates/scripts/calculators) rather than reading, the creator's own proven results, a faster quick win, a professional buyer whose time is expensive;
- down for a broad beginner audience, a pure-reading format, no proof yet.
State the final price and one sentence of reasoning. Prices ending in 9 or 7 are fine; round numbers read as premium. Pick one and stay consistent.

### 3. Fee and goal math
Run the script; never do fee math in your head:
```
python scripts/price_calc.py --price <p> --goal <monthly net> --platform <platform> [--bump-price <b> --bump-rate 0.25]
python scripts/price_calc.py --compare <p1> <p2> <p3> --goal <monthly net>
```
Report: net per sale on each platform, buyers and visitors needed for the goal, and the maximum ad cost per buyer. Platforms change fees; the script prints the date its table was checked, so tell the creator to confirm on the platform's pricing page. Note: Lemon Squeezy closed sign-ups in November 2026 and is winding down, so do not recommend it for new stores.

### 4. Launch ladder
Plan how the price rises, tied to proof, not to the calendar alone. Default ladder: `references/launch-ladder.md` (founding price for the first buyers who give feedback, launch price, full price after a sales or review milestone). Raising prices is a manual decision by the creator; never set up automatic price changes.

### 5. PPP, currency, bundles
- Purchasing power parity: worth turning on when buyers come from many countries and the product is under $100; skip for B2B products. Details in `references/pricing-levers.md`.
- Show local currency if the platform supports it; it lifts conversion for international buyers.
- Bundle price: about 60-70% of the separate total.

### 6. Save
Write price, launch price, ladder milestones, platform, net per sale and the goal math into the Offer section of `product-brief.md`. Log the decision.

## Output format
```
Price: $__  (launch: $__ until <milestone>)
Why: <one sentence>
Anchors: median $__ · best-reviewed $__
Platform: __ · net per sale $__
Goal $__/month net = __ buyers = __ visitors at __% conversion
Max ad cost per buyer: $__ (target under $__)
Ladder: founding $__ (first __ buyers) -> launch $__ -> full $__ after <milestone>
```

## Rules
- Never set prices or discounts to change automatically; the creator changes prices themselves.
- No fake "was $199" anchors. Show a crossed-out price only if the product really sold at it.
- Discounts for new buyers train people to wait. Prefer founding prices with a real end and rewards for existing customers.
