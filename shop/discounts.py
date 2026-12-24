"""Coupon rules for the shop."""

COUPONS = {
    "SAVE10": 10,
    "SAVE25": 25,
}


def apply_coupon(amount, code):
    """Return the amount after taking the coupon's percentage off."""
    if code not in COUPONS:
        raise ValueError(f"Unknown coupon: {code}")
    percent = COUPONS[code]
    return amount * (1 - percent / 100)
