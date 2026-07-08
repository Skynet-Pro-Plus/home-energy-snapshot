# Home Energy Snapshot

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](#license)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![Status: Beta](https://img.shields.io/badge/Status-Beta-yellow.svg)](#status)

> A Flask web application for analyzing home electricity usage, estimating monthly costs, and surfacing actionable energy-saving recommendations.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Home Energy Snapshot lets you model your household electricity consumption appliance-by-appliance. Enter your rooms, appliances, their wattage, and daily usage hours — the app calculates monthly kWh consumption, estimated dollar costs, and provides tailored energy-saving tips based on your usage patterns.

## Key Features

- **Appliance-level energy calculator** — add rooms and appliances with wattage and daily usage hours
- **Dynamic cost estimation** — real-time monthly kWh and dollar cost calculations as you type
- **Energy-saving recommendations** — context-aware tips based on your usage patterns
- **Side-by-side comparison** — see which appliances cost the most at a glance
- **Print-friendly summary** — generate a clean summary for your records
- **Responsive dashboard** — works seamlessly on desktop and mobile

## Quick Start

### Prerequisites

- Python 3.8 or higher

### Installation

```bash
git clone https://github.com/Skynet-Pro-Plus/home-energy-snapshot.git
cd home-energy-snapshot
pip install -e ".[dev]"
```

## Usage

```bash
# Option 1: Flask CLI
flask --app home_energy_snapshot.app run

# Option 2: Direct module
python -m home_energy_snapshot.app
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

1. Add rooms (e.g., Kitchen, Living Room, Bedroom).
2. Add appliances with wattage and estimated daily usage hours.
3. View the dashboard for total monthly cost and per-appliance breakdown.
4. Review energy-saving tips tailored to your usage.

## Project Structure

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

## Tech Stack

- **Backend:** Python, Flask 3.0+
- **Frontend:** HTML/CSS/JS (server-rendered templates)
- **Testing:** pytest

## Testing

```bash
pytest
```

## Contributing

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m 'Add your feature'`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

## License

This project is licensed under the MIT License.
