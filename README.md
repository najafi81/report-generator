# Report Generator with Python

A Python automation project that reads Excel sales data, analyzes the information, and generates an automatic Excel report.

---

## Features

- Read Excel sales data
- Analyze sales performance
- Calculate total sales automatically
- Detect best-selling product
- Generate Excel summary report
- Error handling
- Automated report generation

---

## Technologies Used

- Python
- Pandas
- OpenPyXL
- Excel Automation
- Git
- GitHub

---

## Project Structure

```text
report-generator/
├── data/
│   └── sales_data.xlsx
├── reports/
│   └── sales_report.xlsx
├── screenshots/
│   ├── report-output.png
│   └── excel-summary.png
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/najafi81/report-generator.git
```

Go to project directory:

```bash
cd report-generator
```

Create virtual environment:

```bash
python3 -m venv venv
```

Activate virtual environment:

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Input Excel File

Place the Excel file inside:

```text
data/sales_data.xlsx
```

Example columns:

| Date | Product | Quantity | Price |
|---|---|---|---|

---

## Usage

Run the program:

```bash
python main.py
```

The program will:

1. Read Excel sales data
2. Analyze sales performance
3. Calculate totals
4. Generate automatic Excel report

---

## Generated Report

Output file:

```text
reports/sales_report.xlsx
```

The generated report contains:

### Sheet 1: Sales Data

- Original sales records
- Calculated total sales column

### Sheet 2: Summary

- Total Sales
- Total Orders
- Best Selling Product

---

## Screenshots

### Program Output

![Program Output](screenshots/report-output.png)

### Excel Summary Report

![Excel Summary](screenshots/excel-summary.png)

---

## Future Improvements

- Add charts and graphs
- Generate PDF reports
- Email reports automatically
- Add monthly analysis
- Add dashboard generation
- Use real business datasets

---

## Security Notes

These files should NOT be uploaded to GitHub:

```text
.env
*.docx
```

---

## Author

Meisam

GitHub:
https://github.com/najafi81
