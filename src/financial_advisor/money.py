from decimal import Decimal, ROUND_HALF_UP

PENNY = Decimal("0.01")
HUNDRED = Decimal("100")

def minor_to_major(amount_minor: int) -> Decimal:
    # -1299 -> Decimal("-12.99")
    return (Decimal(amount_minor) / HUNDRED).quantize(PENNY)

def major_to_minor(amount: Decimal) -> int:
    # Decimal("12.99") -> 1299
    quantized = amount.quantize(PENNY, rounding=ROUND_HALF_UP)
    return int(quantized * HUNDRED)

def money_2dp(amount: Decimal) -> Decimal:
    # Decimal("12.9") -> Decimal("12.90")
    return amount.quantize(PENNY, rounding=ROUND_HALF_UP)

def format_gbp(amount: Decimal) -> str:
    # Decimal("12.9") -> "£12.90"
    return f"£{money_2dp(amount):.2f}"