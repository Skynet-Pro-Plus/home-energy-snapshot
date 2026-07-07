# ⚡ Home Energy Snapshot

A Flask web app for analyzing home electricity usage, estimating monthly costs, and getting actionable energy-saving tips.

## ✨ Features

- **Appliance-level energy calculator** — add rooms and appliances with wattage and daily usage hours
- **Dynamic cost estimation** — real-time monthly kWh and dollar cost calculations
- **Energy-saving recommendations** — context-aware tips based on your usage patterns
- **Beautiful, responsive dashboard** — emerald/teal energy-themed UI with card-based layout
- **Side-by-side comparison** — see which appliances cost the most
- **Print-friendly summary** for your records

## 📦 Installation

```bash
cd home-energy-snapshot
pip install -e ".[dev]"
```

## 🚀 Usage

```bash
flask --app home_energy_snapshot.app run
# or
python -m home_energy_snapshot.app
```

Then open http://127.0.0.1:5000 in your browser.

## 🧪 Tests

```bash
pytest
```

## 📁 Structure

```
home-energy-snapshot/
├── home_energy_snapshot/
│   ├── __init__.py
│   ├── app.py              # Flask app & routes
│   ├── calculator.py       # Energy calculation engine
│   └── templates/
│       └── index.html      # Dashboard UI
├── tests/
│   └── test_calculator.py
├── pyproject.toml
└── README.md
```

## 📄 License

MIT
