"""Flask application for Home Energy Snapshot."""

from __future__ import annotations

import json
import os

from flask import Flask, render_template, request, jsonify

from .calculator import (
    APPLIANCE_PRESETS,
    DEFAULT_RATE_PER_KWH,
    generate_snapshot,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "energy-snapshot-dev")


@app.route("/")
def index():
    """Render the dashboard with preset appliances pre-populated."""
    presets_json = json.dumps(
        [
            {"name": name, "watts": watts, "hours_per_day": hours}
            for name, (watts, hours) in sorted(APPLIANCE_PRESETS.items())
        ]
    )
    return render_template(
        "index.html",
        presets=presets_json,
        default_rate=DEFAULT_RATE_PER_KWH,
    )


@app.route("/analyze", methods=["POST"])
def analyze():
    """Accept appliance JSON, return the calculated snapshot."""
    data = request.get_json(silent=True) or {}
    appliances = data.get("appliances", [])
    rate = data.get("rate_per_kwh", DEFAULT_RATE_PER_KWH)

    try:
        rate = float(rate)
    except (TypeError, ValueError):
        rate = DEFAULT_RATE_PER_KWH

    snapshot = generate_snapshot(appliances, rate_per_kwh=rate)
    return jsonify(snapshot)


@app.route("/welcome")
def welcome():
    """JSON welcome endpoint for programmatic checks."""
    return jsonify({
        "app": "Home Energy Snapshot",
        "version": "1.0.0",
        "message": "Welcome! Analyze your home electricity usage and costs.",
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
