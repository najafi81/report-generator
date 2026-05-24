import os
import pandas as pd

# Input Excel file
INPUT_FILE = "data/sales_data.xlsx"

# Output report file
OUTPUT_FILE = "reports/sales_report.xlsx"


def load_data():
    """Load sales data from Excel."""

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    return pd.read_excel(INPUT_FILE)


def analyze_data(df):
    """Analyze sales data."""

    # Create total sales column
    df["Total"] = df["Quantity"] * df["Price"]

    # Calculate summary statistics
    total_sales = df["Total"].sum()

    total_orders = len(df)

    best_selling_product = (
        df.groupby("Product")["Quantity"]
        .sum()
        .idxmax()
    )

    summary = {
        "Total Sales": total_sales,
        "Total Orders": total_orders,
        "Best Selling Product": best_selling_product,
    }

    return df, summary


def generate_report(df, summary):
    """Generate Excel report."""

    os.makedirs("reports", exist_ok=True)

    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        # Save detailed sales data
        df.to_excel(
            writer,
            sheet_name="Sales Data",
            index=False
        )

        # Save summary report
        summary_df = pd.DataFrame(
            list(summary.items()),
            columns=["Metric", "Value"]
        )

        summary_df.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

    print("Report generated successfully.")
    print(f"Saved to: {OUTPUT_FILE}")


def main():
    """Main workflow."""

    try:
        df = load_data()

        analyzed_df, summary = analyze_data(df)

        generate_report(analyzed_df, summary)

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
