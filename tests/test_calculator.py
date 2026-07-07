"""Tests for the Home Energy Snapshot calculator module."""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from home_energy_snapshot.calculator import (
    calculate_appliance_kwh,
    calculate_cost,
    analyze_appliance,
    generate_snapshot,
    generate_tips,
    DEFAULT_RATE_PER_KWH,
    APPLIANCE_PRESETS,
)


def test_calculate_kwh_basic():
    """100W for 10h/day for 30 days = 30 kWh."""
    assert calculate_appliance_kwh(100, 10, 30) == 30.0


def test_calculate_kwh_zero_watts():
    assert calculate_appliance_kwh(0, 10, 30) == 0.0


def test_calculate_kwh_negative_raises():
    with pytest.raises(ValueError):
        calculate_appliance_kwh(-10, 5, 30)


def test_calculate_cost():
    assert calculate_cost(100, 0.15) == 15.0


def test_calculate_cost_negative_kwh():
    with pytest.raises(ValueError):
        calculate_cost(-5, 0.15)


def test_analyze_appliance():
    result = analyze_appliance("LED Bulb", 10, 5, quantity=1)
    assert result["name"] == "LED Bulb"
    assert result["watts"] == 10
    assert result["monthly_kwh"] == 1.5  # 0.01 kW × 5 h × 30 days
    assert result["monthly_cost"] == round(1.5 * DEFAULT_RATE_PER_KWH, 2)
    assert result["daily_kwh"] == 0.05


def test_generate_snapshot_basic():
    appliances = [
        {"name": "Refrigerator", "watts": 150, "hours_per_day": 24},
        {"name": "LED TV", "watts": 70, "hours_per_day": 4},
    ]
    snapshot = generate_snapshot(appliances, rate_per_kwh=0.16)
    assert snapshot["total_kwh"] > 0
    assert snapshot["total_cost"] > 0
    assert snapshot["annual_cost"] == round(snapshot["total_cost"] * 12, 2)
    assert len(snapshot["appliances"]) == 2
    # sorted by cost descending — refrigerator should be more expensive
    assert snapshot["appliances"][0]["monthly_cost"] >= snapshot["appliances"][1]["monthly_cost"]
    assert isinstance(snapshot["tips"], list)


def test_generate_snapshot_empty():
    snapshot = generate_snapshot([])
    assert snapshot["total_kwh"] == 0
    assert snapshot["total_cost"] == 0
    assert len(snapshot["appliances"]) == 0
    assert isinstance(snapshot["tips"], list)


def test_tips_high_usage():
    appliances = [
        {"name": "Air Conditioner (central)", "watts": 3500, "hours_per_day": 24},
    ]
    results = [
        analyze_appliance("Air Conditioner (central)", 3500, 24),
    ]
    tips = generate_tips(results, 2520.0, 0.16)
    # Should have AC tip and high usage tip
    joined = " ".join(tips)
    assert "AC" in joined or "thermostat" in joined
    assert "kWh" in joined


def test_tips_incandescent():
    results = [analyze_appliance("Incandescent Bulb (60W)", 60, 5)]
    tips = generate_tips(results, 9.0, 0.16)
    joined = " ".join(tips)
    assert "LED" in joined or "incandescent" in joined.lower()


def test_presets_populated():
    """APPLIANCE_PRESETS should contain common appliances."""
    assert "Refrigerator" in APPLIANCE_PRESETS
    assert len(APPLIANCE_PRESETS) >= 15
    for name, (w, h) in APPLIANCE_PRESETS.items():
        assert isinstance(w, (int, float))
        assert isinstance(h, (int, float))


def test_snapshot_with_quantity():
    """Quantity multiplier should scale kWh and cost."""
    single = analyze_appliance("LED Bulb", 10, 5, quantity=1)
    double = analyze_appliance("LED Bulb", 10, 5, quantity=2)
    assert double["monthly_kwh"] == pytest.approx(single["monthly_kwh"] * 2)
    assert double["monthly_cost"] == pytest.approx(single["monthly_cost"] * 2)
