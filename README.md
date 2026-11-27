# Online Retail Sales and Repeat Purchases

How do sales change over time, and can purchase history help identify customers who will order again within 60 days? This project starts with the retailer’s invoice data. The current milestone is a Python profile of the source workbook.

## What the data shows

The workbook has **541,909 invoice lines** and **25,900 distinct invoice numbers**, including **3,836 cancellation invoices**. One bill can span several rows, so order counts need to use distinct qualifying invoice numbers.

**135,080 lines (24.9%) have no customer ID.** Those lines can still contribute to sales if they meet the sales rules. Repeat-purchase analysis requires a customer ID to connect orders over time.

The workbook runs from **1 December 2010 to 9 December 2011**. December 2011 is a partial month, and a 60-day prediction can only be evaluated when the full outcome window is visible in the data.

The [full profile](data_profile.json) also records negative quantities, zero or negative unit prices, and exact repeated rows. The profiling script counts them without modifying the workbook.

## Run the profile

Download [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online-retail), extract the Excel workbook, and place it in the repository folder. From that folder, run the following with Python 3.11 or 3.12:

```bash
python -m pip install -r requirements.txt
python profile_data.py "Online Retail.xlsx"
```

Use your local workbook name if it differs. The script also accepts the original UCI ZIP and prints the same JSON summary. The workbook is downloaded separately.

## Next steps

Define which invoice lines count as sales, then calculate monthly sales, order value, and repeat-purchase rates in DuckDB. Use those metrics in Power BI and compare a 60-day repeat-purchase model with a recency baseline on a later period.

Dataset citation: Daqing Chen, *Online Retail*, UCI Machine Learning Repository. [DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33).
