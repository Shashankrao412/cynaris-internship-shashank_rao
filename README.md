# Retail Sales Analytics

A beginner-friendly data analytics project using Python, SQL, Excel, and Power
BI. It uses a small synthetic retail dataset so the workflow can be run without
external data or credentials.

## Project workflow

```text
Raw CSV -> Python cleaning -> cleaned CSV + SQLite database + Excel report
                                                    -> Power BI dashboard
```

The raw sample intentionally includes whitespace, a duplicate transaction, an
invalid date, and an invalid quantity. The cleaning pipeline normalizes fields,
removes duplicate and invalid records, calculates revenue, and produces
reusable outputs.

## Requirements

- Python 3.11 or newer
- Git
- Excel and Power BI Desktop for the optional dashboard steps

## Run the project

From the repository folder in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\analytics.py
python -m unittest discover -s tests
```

The pipeline creates:

- `data/processed/cleaned_sales.csv`
- `data/processed/retail_sales.db` with a `sales` table
- `reports/sales_summary.xlsx` with monthly, category, region, and detailed
  transaction sheets

Generated files are excluded from Git. SQL analysis examples are in
[`sql/analysis_queries.sql`](sql/analysis_queries.sql), and dashboard steps are
in [`docs/power-bi-and-excel.md`](docs/power-bi-and-excel.md).

## Git and GitHub practice

Start from an up-to-date `main` branch and use a descriptive feature branch:

```powershell
git switch main
git pull origin main
git switch -c feat/cynaris-data-analytics-your-name
```

After making and testing your changes:

```powershell
git status
git add README.md requirements.txt .gitignore data src sql tests docs
git commit -m "feat(analytics): add retail sales analysis pipeline"
git push -u origin feat/cynaris-data-analytics-your-name
```

Then open GitHub and create a Pull Request from your feature branch into
`main`. Describe the change, list the validation command you ran, and request a
review. Do not commit directly to `main` or `production`.
