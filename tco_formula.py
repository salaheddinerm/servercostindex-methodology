"""
Reference 24-month TCO & Renewal Jump calculator used by ServerCostIndex.
Methodology only — contains zero proprietary dataset records.
"""


def compute_24m_tco(
    entry_price: float,
    renewal_price: float,
    billing_period: str = "monthly",
    setup_fee: float = 0.0,
    promo_months: int = 1,
) -> dict[str, float]:
    period = billing_period.lower().strip()
    if period in ("annual", "yearly"):
        tco_24m = setup_fee + entry_price + renewal_price
        eff_monthly = tco_24m / 24.0
        jump_pct = ((renewal_price - entry_price) / entry_price * 100.0) if entry_price > 0 else 0.0
    else:
        pm = max(1, min(12, promo_months))
        tco_24m = setup_fee + (pm * entry_price) + ((24 - pm) * renewal_price)
        eff_monthly = tco_24m / 24.0
        jump_pct = ((renewal_price - entry_price) / entry_price * 100.0) if entry_price > 0 else 0.0

    return {
        "tco_24m": round(tco_24m, 2),
        "effective_monthly": round(eff_monthly, 2),
        "renewal_jump_pct": round(max(0.0, jump_pct), 1),
    }
