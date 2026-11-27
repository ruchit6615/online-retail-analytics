"""Summarize the original UCI workbook before applying cleaning rules."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UCI ZIP file or extracted XLSX workbook")
    args = parser.parse_args()

    # Treat invoice and product identifiers as labels, including cancellation prefixes.
    column_types = {"InvoiceNo": "string", "StockCode": "string"}
    if args.source.suffix.lower() == ".zip":
        with ZipFile(args.source) as archive, archive.open("Online Retail.xlsx") as workbook:
            rows = pd.read_excel(workbook, dtype=column_types)
    else:
        rows = pd.read_excel(args.source, dtype=column_types)

    cancellation = rows["InvoiceNo"].str.upper().str.startswith("C", na=False)
    report = {
        "invoice_lines": len(rows),
        "columns": rows.columns.tolist(),
        "first_invoice_at": rows["InvoiceDate"].min().isoformat(),
        "last_invoice_at": rows["InvoiceDate"].max().isoformat(),
        "distinct_invoices": int(rows["InvoiceNo"].nunique()),
        "distinct_known_customers": int(rows["CustomerID"].nunique()),
        "missing_by_column": rows.isna().sum().to_dict(),
        "cancellation_lines": int(cancellation.sum()),
        "cancellation_invoices": int(rows.loc[cancellation, "InvoiceNo"].nunique()),
        "negative_quantity_lines": int(rows["Quantity"].lt(0).sum()),
        "nonpositive_unit_price_lines": int(rows["UnitPrice"].le(0).sum()),
        "exact_duplicate_lines_after_first": int(rows.duplicated().sum()),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
