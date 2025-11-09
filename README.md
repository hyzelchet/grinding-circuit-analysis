Grinding Circuit Analysis • Time-series process data project

# Grinding Circuit Performance Analysis

**Author:** Hyzel Lagat  
**Updated:** November 2025

This repository contains a miniature, reproducible analysis of a grinding circuit (milling) dataset using Python. 
The goal is to demonstrate time-series analysis, process interpretation, and clear communication of findings relevant to metallurgy / process engineering roles.

## Project Structure
```
.
├── data/
│   └── mill_throughput_data.csv        # Hourly operating data (10 days)
├── notebooks/
│   └── grinding_circuit_analysis.ipynb # Reproducible analysis notebook
├── src/
│   └── analysis.py                     # Script version of the analysis
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Dataset
Columns:
- `timestamp`: timestamp for each hourly sample
- `ore_feed_rate_tph`: ore feed rate to the mill (tons/hour)
- `mill_power_kw`: mill power draw (kW)
- `percent_solids`: slurry % solids in the mill
- `product_size_microns`: product particle size (µm)

## How to Run (Quick Start)
```bash
# 1) Create environment (optional)
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the analysis script
python src/analysis.py

# 4) Or open the notebook
jupyter notebook notebooks/grinding_circuit_analysis.ipynb
```
This will generate plots and print a correlation matrix. The notebook contains the full workflow and commentary.

## Summary of Findings (Short)
- Ore feed rate fluctuated noticeably → indicates inconsistent feed control.
- Mill power tracked feed rate as expected → load response normal.
- Percent solids varied → water addition/density control instability likely.
- Product size was variable → alternating overloaded/underloaded mill conditions.

## License
MIT — see `LICENSE`.
