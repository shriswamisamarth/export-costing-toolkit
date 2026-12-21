"""Deterministic export costing. Formulas only, no guessing."""
from __future__ import annotations

import math


def bags_needed(tonnes: float, kg_per_bag: float) -> int:
    """Bags required for a weight, partial bags rounded up."""
    if tonnes <= 0 or kg_per_bag <= 0:
        raise ValueError("tonnes and kg_per_bag must be positive")
    return math.ceil(tonnes * 1000 / kg_per_bag)


def landed_cost(unit_price, units, freight_total=0.0,
                insurance_total=0.0, duty_percent=0.0) -> dict:
    """Per-unit landed cost with each component broken out."""
    if units <= 0:
        raise ValueError("units must be positive")
    goods = unit_price * units
    duty = (goods + freight_total + insurance_total) * duty_percent / 100
    total = goods + freight_total + insurance_total + duty
    return {
        "goods_total": round(goods, 2),
        "freight_total": round(freight_total, 2),
        "insurance_total": round(insurance_total, 2),
        "duty_total": round(duty, 2),
        "grand_total": round(total, 2),
        "per_unit_landed": round(total / units, 4),
    }


def cbam_flag(destination_is_eu: bool, hs_code: str,
              verified_emissions: bool) -> str | None:
    """Warn when an EU HS 7318 shipment lacks verified emissions data."""
    code = hs_code.replace(".", "").strip()
    if destination_is_eu and code.startswith("7318") and not verified_emissions:
        return ("CBAM risk: EU HS 7318 without verified embedded-emissions "
                "data may be charged on default values plus mark-up.")
    return None
