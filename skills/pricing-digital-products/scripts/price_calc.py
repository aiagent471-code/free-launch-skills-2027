#!/usr/bin/env python3
"""Fee, profit and sales-goal calculator for digital products.

Run it instead of doing fee math by hand. Examples:
  python scripts/price_calc.py --price 49
  python scripts/price_calc.py --price 49 --goal 1000 --conversion 0.03
  python scripts/price_calc.py --price 49 --bump-price 12 --bump-rate 0.25 --platform gumroad
  python scripts/price_calc.py --compare 19 29 39 49 79

Fee table below was checked on the date in FEES_CHECKED. Platforms change fees:
open the platform's pricing page and update the table if it differs.
Taxes (VAT/sales tax) are added on top of the price by the platform for the buyer
and are not part of the creator's revenue, so they are left out here.
"""
import argparse
import sys

FEES_CHECKED = "2026-12"

# percent = share of the sale price, fixed = per-sale amount in USD,
# monthly = plan cost per month. Card processing is included where the platform
# charges it separately (standard Stripe/PayPal card rate, about 2.9% + $0.30).
PLATFORMS = {
    "gumroad": {"label": "Gumroad (direct sale)", "percent": 0.10 + 0.029, "fixed": 0.50 + 0.30, "monthly": 0},
    "gumroad-discover": {"label": "Gumroad (Discover marketplace sale)", "percent": 0.30, "fixed": 0.0, "monthly": 0},
    "payhip-free": {"label": "Payhip Free", "percent": 0.05 + 0.029, "fixed": 0.30, "monthly": 0},
    "payhip-plus": {"label": "Payhip Plus", "percent": 0.02 + 0.029, "fixed": 0.30, "monthly": 29},
    "payhip-pro": {"label": "Payhip Pro", "percent": 0.00 + 0.029, "fixed": 0.30, "monthly": 99},
    "stan-creator": {"label": "Stan Creator", "percent": 0.00 + 0.029, "fixed": 0.30, "monthly": 29},
    "stripe-own-site": {"label": "Own site + Stripe", "percent": 0.029, "fixed": 0.30, "monthly": 0},
}


def net_per_sale(price, platform):
    """Money the creator keeps from one sale, before income tax."""
    p = PLATFORMS[platform]
    return price - price * p["percent"] - p["fixed"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--price", type=float, help="product price in USD")
    ap.add_argument("--platform", default="gumroad", choices=sorted(PLATFORMS))
    ap.add_argument("--goal", type=float, help="monthly net income goal in USD")
    ap.add_argument("--conversion", type=float, default=0.03,
                    help="product page conversion rate as a fraction (0.03 = 3%%, a typical average)")
    ap.add_argument("--bump-price", type=float, default=0.0, help="order bump / add-on price")
    ap.add_argument("--bump-rate", type=float, default=0.0, help="share of buyers who take the bump (0.25 = 25%%)")
    ap.add_argument("--refund-rate", type=float, default=0.02, help="expected refund share (0.02 = 2%%)")
    ap.add_argument("--compare", type=float, nargs="+", help="compare several prices on one platform")
    a = ap.parse_args()

    if not a.price and not a.compare:
        ap.error("give --price or --compare")
    for v, name in [(a.conversion, "conversion"), (a.bump_rate, "bump-rate"), (a.refund_rate, "refund-rate")]:
        if not 0 <= v <= 1:
            sys.exit(f"--{name} must be a fraction between 0 and 1 (e.g. 0.03), got {v}")

    print(f"Fees as checked {FEES_CHECKED}. Verify on the platform's pricing page before publishing numbers.\n")

    if a.compare:
        print(f"Platform: {PLATFORMS[a.platform]['label']}")
        print(f"{'price':>7} {'net/sale':>9} {'keep %':>7} {'sales for goal':>15}")
        for price in a.compare:
            n = net_per_sale(price, a.platform)
            need = f"{a.goal / n:,.0f}" if a.goal and n > 0 else "-"
            print(f"{price:>7.2f} {n:>9.2f} {n / price * 100:>6.1f}% {need:>15}")
        return

    price = a.price
    print(f"Price ${price:.2f} on each platform (one sale):")
    for key, p in PLATFORMS.items():
        n = net_per_sale(price, key)
        print(f"  {p['label']:<38} net ${n:7.2f}  ({n / price * 100:5.1f}%)  + ${p['monthly']}/mo plan")

    n = net_per_sale(price, a.platform)
    bump_net = net_per_sale(a.bump_price, a.platform) if a.bump_price else 0.0
    per_buyer = (n + a.bump_rate * bump_net) * (1 - a.refund_rate)
    print(f"\nOn {PLATFORMS[a.platform]['label']}:")
    print(f"  net per buyer incl. bump and refunds: ${per_buyer:.2f}")
    print(f"  max ad cost per buyer to break even: ${per_buyer:.2f}  (aim for under ${per_buyer * 0.5:.2f} to profit)")
    if a.goal:
        monthly = PLATFORMS[a.platform]["monthly"]
        buyers = (a.goal + monthly) / per_buyer
        visitors = buyers / a.conversion
        print(f"  for ${a.goal:,.0f}/month net: {buyers:,.0f} buyers/month "
              f"= {visitors:,.0f} product-page visitors at {a.conversion * 100:.1f}% conversion")

    # Plan break-even: revenue where a paid plan beats the free one on the same platform family.
    print("\nPayhip plan break-even (monthly gross sales where the paid plan becomes cheaper):")
    print("  Free -> Plus at about $967/month; Plus -> Pro at about $3,500/month (3% fee difference vs $70).")


if __name__ == "__main__":
    main()
