# LV Fleet Maintenance Kit

Open-source diagnostics, structured fault-tree checklists, and lightweight Python utilities for **Toyota Land Cruiser, Hilux, and Prado** light vehicle fleets operating in demanding mining and industrial environments.

## Why This Exists
Practical, field-ready open-source tooling for mechanical engineers and light vehicle technicians—especially in remote or heavy-duty operations—is rare. This project captures repeatable diagnostic workflows, preventative maintenance (PM) structures, and shift handover checks in simple, version-controlled formats that anyone can run offline or adapt to their own fleet.

## Features (v0.1.0)
- **Structured Fault Trees (`checklists/`):** Machine-readable JSON checklists for mechanical and electrical diagnostics.
- **Offline Diagnostics CLI (`src/diag_cli.py`):** Zero-dependency Python script to quickly search symptoms and step-by-step checks.
- **Automated Tests (`tests/`):** Basic validation suite ensuring checklist integrity and search accuracy.

## Quick Start
```bash
git clone [https://github.com/Mchacky-Theyang/lv-fleet-maintenance-kit.git](https://github.com/Mchacky-Theyang/lv-fleet-maintenance-kit.git)
cd lv-fleet-maintenance-kit
python src/diag_cli.py
