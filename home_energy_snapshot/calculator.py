"""Energy calculation engine — wattage, kWh, cost estimation, and tips.

This module contains zero web-framework dependencies so it can be unit-tested
in isolation.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
DEFAULT_RATE_PER_KWH = 0.16  # US national average, $/kWh
HOURS_PER_MONTH = 30.44 * 24  # average days/month × 24h
WATTS_PER_KW = 1000


# ---------------------------------------------------------------------------
# Common appliance presets (watts, default daily hours)
# ---------------------------------------------------------------------------
APPLIANCE_PRESETS: Dict[str, Tuple[float, float]] = {
    "Refrigerator": (150, 24),
    "Air Conditioner (central)": (3500, 8),
    "Air Conditioner (window)": (900, 8),
    "Electric Water Heater": (4000, 3),
    "Clothes Dryer": (3000, 1),
    "Washing Machine": (500, 1),
    "Dishwasher": (1800, 1.5),
    "Oven / Range": (2400, 1),
    "Microwave": (1200, 0.5),
    "LED TV (55\")": (70, 4),
    "LED Light Bulb": (10, 5),
    "Incandescent Bulb (60W)": (60, 5),
    "Desktop Computer": (200, 6),
    "Laptop": (65, 6),
    "Game Console": (150, 2),
    "Ceiling Fan": (75, 8),
    "Space Heater": (1500, 4),
    "Electric Vehicle Charger": (7200, 4),
    "Pool Pump": (1100, 8),
    "Well Pump": (750, 2),
}


def calculate_appliance_kwh(watts: float, hours_per_day: float, days: float = 30) -> float:
    """Return monthly kWh for a single appliance.

    >>> calculate_appliance_kwh(100, 10, 30)
    30.0
    """
    if watts < 0 or hours_per_day < 0:
        raise ValueError("Watts and hours must be non-negative.")
    return round((watts / WATTS_PER_KW) * hours_per_day * days, 2)


def calculate_cost(kwh: float, rate_per_kwh: float = DEFAULT_RATE_PER_KWH) -> float:
    """Convert kWh into a dollar amount."""
    if kwh < 0 or rate_per_kwh < 0:
        raise ValueError("kWh and rate must be non-negative.")
    return round(kwh * rate_per_kwh, 2)


def analyze_appliance(
    name: str,
    watts: float,
    hours_per_day: float,
    quantity: int = 1,
    rate_per_kwh: float = DEFAULT_RATE_PER_KWH,
) -> Dict[str, Any]:
    """Full per-appliance breakdown for the dashboard."""
    kwh = calculate_appliance_kwh(watts, hours_per_day) * quantity
    cost = calculate_cost(kwh, rate_per_kwh)
    daily_kwh = round((watts / WATTS_PER_KW) * hours_per_day * quantity, 3)
    return {
        "name": name,
        "watts": watts,
        "hours_per_day": hours_per_day,
        "quantity": quantity,
        "monthly_kwh": kwh,
        "monthly_cost": cost,
        "daily_kwh": daily_kwh,
    }


def generate_snapshot(
    appliances: List[Dict[str, Any]],
    rate_per_kwh: float = DEFAULT_RATE_PER_KWH,
) -> Dict[str, Any]:
    """Analyse a list of appliance dicts and return the full snapshot.

    Each appliance dict should have: ``name``, ``watts``, ``hours_per_day``,
    and optionally ``quantity``.
    """
    results: List[Dict[str, Any]] = []
    total_kwh = 0.0
    total_cost = 0.0

    for item in appliances:
        qty = item.get("quantity", 1)
        data = analyze_appliance(
            name=item.get("name", "Unknown"),
            watts=item.get("watts", 0),
            hours_per_day=item.get("hours_per_day", 0),
            quantity=qty,
            rate_per_kwh=rate_per_kwh,
        )
        results.append(data)
        total_kwh += data["monthly_kwh"]
        total_cost += data["monthly_cost"]

    # Sort by cost descending
    results.sort(key=lambda x: x["monthly_cost"], reverse=True)

    tips = generate_tips(results, total_kwh, rate_per_kwh)

    return {
        "appliances": results,
        "total_kwh": round(total_kwh, 2),
        "total_cost": round(total_cost, 2),
        "rate_per_kwh": rate_per_kwh,
        "tips": tips,
        "annual_cost": round(total_cost * 12, 2),
        "annual_kwh": round(total_kwh * 12, 2),
        "co2_lbs_month": round(total_kwh * 0.85, 1),  # approx lbs CO₂ per kWh
    }


def generate_tips(
    appliances: List[Dict[str, Any]],
    total_kwh: float,
    rate_per_kwh: float,
) -> List[str]:
    """Context-aware energy-saving recommendations."""
    tips: List[str] = []

    # Incandescent bulbs
    for a in appliances:
        if "incandescent" in a["name"].lower():
            tips.append(
                "💡 Switch incandescent bulbs to LEDs — you'll use up to 85% less energy "
                "for the same brightness."
            )
            break

    # High-usage AC
    for a in appliances:
        if "air condition" in a["name"].lower() and a["monthly_kwh"] > 200:
            tips.append(
                "❄️ Your AC is a top energy consumer. Setting it 2°F higher or using a "
                "smart thermostat can save 5–10% on cooling costs."
            )
            break

    # Space heater
    for a in appliances:
        if "space heater" in a["name"].lower():
            tips.append(
                "🔥 Space heaters are very expensive to run. Consider zone heating or "
                "improving insulation to reduce reliance."
            )
            break

    # Water heater
    for a in appliances:
        if "water heater" in a["name"].lower():
            tips.append(
                "🚿 Lower your water heater thermostat to 120°F and install low-flow "
                "showerheads to cut water heating costs by up to 15%."
            )
            break

    # Overall usage
    if total_kwh > 1000:
        tips.append(
            f"📊 Your estimated {total_kwh:,.0f} kWh/month is above the US average "
            f"(~877 kWh). Focus on your top 3 energy consumers for the biggest savings."
        )
    elif total_kwh > 0:
        tips.append(
            f"✅ Your estimated {total_kwh:,.0f} kWh/month is within a reasonable range. "
            f"Keep monitoring to catch any seasonal spikes."
        )

    # Dryer tip
    for a in appliances:
        if "dryer" in a["name"].lower():
            tips.append(
                "👕 Air-drying clothes or using the dryer's moisture-sensor setting can "
                "save $50–100/year."
            )
            break

    # EV tip
    for a in appliances:
        if "electric vehicle" in a["name"].lower() or "ev" in a["name"].lower():
            tips.append(
                "🚗 Charge your EV during off-peak hours (usually 11 PM – 7 AM) to take "
                "advantage of lower time-of-use rates."
            )
            break

    if not tips:
        tips.append(
            "🌱 Add more appliances to get personalized energy-saving recommendations."
        )

    return tips
