from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


# --------------------------------------------------
# STEP 1: CREATE SAMPLE SALES DATA
# --------------------------------------------------

sales_data = [
    ["2026-06-01", "Laptop", "Electronics", "North", 3, 900],
    ["2026-06-02", "Desk Chair", "Furniture", "South", 5, 180],
    ["2026-06-03", "Monitor", "Electronics", "East", 4, 300],
    ["2026-06-04", "Standing Desk", "Furniture", "West", 2, 450],
    ["2026-06-05", "Keyboard", "Electronics", "North", 10, 75],
    ["2026-06-07", "Printer", "Office Equipment", "South", 3, 250],
    ["2026-06-10", "Laptop", "Electronics", "East", 2, 900],
    ["2026-06-12", "Desk Chair", "Furniture", "West", 6, 180],
    ["2026-06-15", "Mouse", "Electronics", "North", 12, 40],
    ["2026-06-18", "Filing Cabinet", "Office Equipment", "South", 4, 220],
    ["2026-06-21", "Monitor", "Electronics", "East", 5, 300],
    ["2026-06-24", "Standing Desk", "Furniture", "West", 3, 450],
]


# Create the source workbook
source_workbook = Workbook()

source_sheet = source_workbook.active
source_sheet.title = "Sales Data"

headers = [
    "Date",
    "Product",
    "Category",
    "Region",
    "Units Sold",
    "Unit Price"
]

source_sheet.append(headers)

# Add each sales record to the worksheet
for row in sales_data:
    source_sheet.append(row)

source_workbook.save("sales_data.xlsx")

print("sales_data.xlsx created successfully!")


# --------------------------------------------------
# STEP 2: LOAD THE SALES DATA
# --------------------------------------------------

source_workbook = load_workbook("sales_data.xlsx")
source_sheet = source_workbook["Sales Data"]


# --------------------------------------------------
# STEP 3: CREATE THE MONTHLY REPORT
# --------------------------------------------------

report_workbook = Workbook()

report_sheet = report_workbook.active
report_sheet.title = "Monthly Report"


# --------------------------------------------------
# STEP 4: CREATE THE REPORT TITLE
# --------------------------------------------------

report_sheet.merge_cells("A1:G1")

report_sheet["A1"] = "June 2026 Monthly Sales Report"

report_sheet["A1"].font = Font(
    bold=True,
    size=18,
    color="FFFFFF"
)

report_sheet["A1"].fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

report_sheet["A1"].alignment = Alignment(
    horizontal="center",
    vertical="center"
)

report_sheet.row_dimensions[1].height = 30


# --------------------------------------------------
# STEP 5: CREATE COLUMN HEADERS
# --------------------------------------------------

report_headers = [
    "Date",
    "Product",
    "Category",
    "Region",
    "Units Sold",
    "Unit Price",
    "Total Sales"
]

for column_number, header in enumerate(report_headers, start=1):
    cell = report_sheet.cell(
        row=3,
        column=column_number,
        value=header
    )

    cell.font = Font(
        bold=True,
        color="FFFFFF"
    )

    cell.fill = PatternFill(
        fill_type="solid",
        fgColor="5B9BD5"
    )

    cell.alignment = Alignment(horizontal="center")


# --------------------------------------------------
# STEP 6: COPY SALES DATA INTO THE REPORT
# --------------------------------------------------

report_row = 4

for source_row in source_sheet.iter_rows(
    min_row=2,
    values_only=True
):
    for column_number, value in enumerate(source_row, start=1):
        report_sheet.cell(
            row=report_row,
            column=column_number,
            value=value
        )

    # Add an Excel formula for Total Sales
    report_sheet.cell(
        row=report_row,
        column=7,
        value=f"=E{report_row}*F{report_row}"
    )

    report_row += 1


# --------------------------------------------------
# STEP 7: CREATE TOTAL ROW
# --------------------------------------------------

last_data_row = report_row - 1
total_row = report_row

report_sheet.cell(
    row=total_row,
    column=4,
    value="Monthly Totals"
)

report_sheet.cell(
    row=total_row,
    column=5,
    value=f"=SUM(E4:E{last_data_row})"
)

report_sheet.cell(
    row=total_row,
    column=7,
    value=f"=SUM(G4:G{last_data_row})"
)

for cell in report_sheet[total_row]:
    cell.font = Font(bold=True)

    cell.fill = PatternFill(
        fill_type="solid",
        fgColor="D9EAF7"
    )


# --------------------------------------------------
# STEP 8: ADD A REGION SUMMARY
# --------------------------------------------------

summary_start_row = total_row + 3

report_sheet.merge_cells(
    start_row=summary_start_row,
    start_column=1,
    end_row=summary_start_row,
    end_column=3
)

summary_title = report_sheet.cell(
    row=summary_start_row,
    column=1,
    value="Sales by Region"
)

summary_title.font = Font(
    bold=True,
    size=14,
    color="FFFFFF"
)

summary_title.fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

summary_title.alignment = Alignment(horizontal="center")


summary_header_row = summary_start_row + 1

report_sheet.cell(
    row=summary_header_row,
    column=1,
    value="Region"
)

report_sheet.cell(
    row=summary_header_row,
    column=2,
    value="Units Sold"
)

report_sheet.cell(
    row=summary_header_row,
    column=3,
    value="Total Sales"
)

for cell in report_sheet[summary_header_row][:3]:
    cell.font = Font(
        bold=True,
        color="FFFFFF"
    )

    cell.fill = PatternFill(
        fill_type="solid",
        fgColor="5B9BD5"
    )


regions = ["North", "South", "East", "West"]

for index, region in enumerate(regions, start=summary_header_row + 1):
    report_sheet.cell(
        row=index,
        column=1,
        value=region
    )

    report_sheet.cell(
        row=index,
        column=2,
        value=(
            f'=SUMIF($D$4:$D${last_data_row},'
            f'A{index},$E$4:$E${last_data_row})'
        )
    )

    report_sheet.cell(
        row=index,
        column=3,
        value=(
            f'=SUMIF($D$4:$D${last_data_row},'
            f'A{index},$G$4:$G${last_data_row})'
        )
    )


# --------------------------------------------------
# STEP 9: FORMAT THE WORKSHEET
# --------------------------------------------------

thin_border = Border(
    left=Side(style="thin", color="B7B7B7"),
    right=Side(style="thin", color="B7B7B7"),
    top=Side(style="thin", color="B7B7B7"),
    bottom=Side(style="thin", color="B7B7B7")
)

# Add borders and alignment to the main sales table
for row in report_sheet.iter_rows(
    min_row=3,
    max_row=total_row,
    min_col=1,
    max_col=7
):
    for cell in row:
        cell.border = thin_border


# Format currency columns
for row_number in range(4, total_row + 1):
    report_sheet.cell(
        row=row_number,
        column=6
    ).number_format = "$#,##0.00"

    report_sheet.cell(
        row=row_number,
        column=7
    ).number_format = "$#,##0.00"


# Format summary currency
for row_number in range(
    summary_header_row + 1,
    summary_header_row + 5
):
    report_sheet.cell(
        row=row_number,
        column=3
    ).number_format = "$#,##0.00"


# Add borders to the region summary
for row in report_sheet.iter_rows(
    min_row=summary_header_row,
    max_row=summary_header_row + 4,
    min_col=1,
    max_col=3
):
    for cell in row:
        cell.border = thin_border


# --------------------------------------------------
# STEP 10: ADJUST COLUMN WIDTHS
# --------------------------------------------------

column_widths = {
    "A": 14,
    "B": 20,
    "C": 20,
    "D": 12,
    "E": 12,
    "F": 14,
    "G": 16
}

for column_letter, width in column_widths.items():
    report_sheet.column_dimensions[column_letter].width = width


# --------------------------------------------------
# STEP 11: FREEZE PANES AND ADD FILTERS
# --------------------------------------------------

report_sheet.freeze_panes = "A4"

report_sheet.auto_filter.ref = f"A3:G{last_data_row}"


# --------------------------------------------------
# STEP 12: SAVE THE FINISHED REPORT
# --------------------------------------------------

report_workbook.save("monthly_sales_report.xlsx")

print("Monthly sales report created successfully!")