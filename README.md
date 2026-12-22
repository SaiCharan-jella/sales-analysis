# Sales Analysis

A small Python script that reads sales records from CSV, calculates a total for
each item, and exports the results in JSON, CSV, and Excel formats.

## Requirements

- Python 3.10 or newer

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

From the project directory, run:

```bash
python analyzer.py
```

The script reads `data/sales.csv` and writes the processed files to `output/`:

- `sales_data.json`
- `sales_data.csv`
- `sales_data.xlsx`

Each output includes a `total` column calculated from `quantity * price`. The
script also prints the number of records processed and the grand total.
