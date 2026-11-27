# Online Retail Sales and Repeat Purchase Prediction

An end-to-end portfolio project using Python, DuckDB SQL, scikit-learn, and Power BI. The business questions are how sales and repeat purchasing vary over time, and whether past purchases help predict which existing customers will buy again within 60 days.

## Day 1 — Understand the raw data

The [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online-retail) contains invoice lines from a UK online retailer. Source: Daqing Chen, *Online Retail*, UCI Machine Learning Repository, DOI [10.24432/C5BW33](https://doi.org/10.24432/C5BW33).

Each row is a product line on an invoice. One invoice can appear on several rows, and a customer can have several invoices. Count distinct invoice numbers to count invoices. A row count measures the number of product lines.

### Reproduce the profile

Use Python 3.11 or 3.12. Download the ZIP from the UCI page and save it as `data/raw/uci.zip` relative to this README. Keep the original download intact so we can repeat the analysis.

```sh
python -m pip install -r requirements.txt
python profile_data.py data/raw/uci.zip
```

The script also accepts the extracted workbook as its argument. See `data_profile.json` for the observed output from the UCI download.

### Read the code from top to bottom

1. `argparse` accepts the path to your copy of the source file. `ZipFile` opens the workbook inside the ZIP, and pandas loads the rows into a DataFrame, which works like a table.
2. `dtype` keeps invoice and product IDs as text. IDs name things and invoice IDs can include a letter, such as the cancellation prefix C.
3. `str.startswith` marks cancellation lines. Counting those rows and counting their distinct invoice numbers answers two different questions.
4. `isna().sum()` counts blanks by column. A missing customer ID means we cannot assign that purchase to a customer, even if the line is usable for sales analysis.
5. The script also counts negative quantities, nonpositive prices, and exact repeats. These checks can overlap. We will inspect suspicious lines before deciding how to treat them.
6. `json.dumps` prints the results in a format that people and programs can read. The profile preserves the original rows and their counts, giving us a reference for checking the cleaning stage.

**Try it yourself**. Explain why dividing revenue by the number of invoice lines would give revenue per line rather than average order value. Which identifier should you count for average order value after defining which sales qualify?

## Five-day plan

| Day | Deliverable |
| --- | --- |
| 1 | Runnable raw-data profile and documented observations |
| 2 | Cleaning rules, reconciled counts, and DuckDB queries for sales, order value, and repeat purchases |
| 3 | 60-day prediction baseline and logistic regression, evaluated on a later time window |
| 4 | Two interactive Power BI pages for sales and repeat purchasing using Windows and Power BI Desktop |
| 5 | Verify report interactions, document findings and limitations, and package the portfolio deliverables |

For repeat purchase prediction, features use transactions before the cutoff, and labels indicate whether customers purchased within the next 60 days. Both training and evaluation need fully observed outcome windows, with the training labels available by the evaluation cutoff.
