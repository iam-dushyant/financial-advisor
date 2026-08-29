from decimal import Decimal
from financial_advisor.money import (
minor_to_major, major_to_minor, money_2dp, format_gbp
)

def test_minor_to_major_debit():
    assert minor_to_major(-1299) == Decimal("-12.99")

def test_minor_to_major_credit():
    assert minor_to_major(250000) == Decimal("2500.00")

def test_money_is_two_decimal_places():
    assert money_2dp(Decimal("12.9")) == Decimal("12.90")

def test_format_gbp():
    assert format_gbp(Decimal("1234.5")) == "£1234.50"

def test_round_trip():
    assert major_to_minor(minor_to_major(-1299)) == -1299