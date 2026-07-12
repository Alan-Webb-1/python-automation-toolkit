import csv
import json
from datetime import datetime


# --------------------------------------------------
# STEP 1: CREATE SAMPLE CSV SALES DATA
# --------------------------------------------------

sales_data = [
    ["sale_id", "date", "product", "category", "region", "units_sold", "unit_price"],
    [1001, "2026-06-01", "Laptop", "Electronics", "North", 3, 900.00],
    [1002, "2026-06-02", "Desk Chair", "Furniture", "South", 5, 180.00],
    [1003, "2026-06-03", "Monitor", "Electronics", "East", 4, 300.00],
    [1004, "2026-06-04", "Standing Desk", "Furniture", "West", 2, 450.00],
    [1005, "2026-06-05", "Keyboard", "Electronics", "North", 10, 75.00],
    [1006, "2026-06-07", "Printer", "Office Equipment", "South", 3, 250.00],
    [1007, "2026-06-10", "Laptop", "Electronics", "East", 2, 900.00],
    [1008, "2026-06-12", "Desk Chair", "Furniture", "West", 6, 180.00]
]


with open("sales_data.csv", "w", newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(sales_data)

print("sales_data.csv created successfully!")


# --------------------------------------------------
# STEP 2: READ THE CSV FILE
# --------------------------------------------------

sales_records = []

with open("sales_data.csv", "r") as csv_file:
    reader = csv.DictReader(csv_file)

    for row in reader:
        sales_records.append(row)


# --------------------------------------------------
# STEP 3: CLEAN AND CONVERT DATA TYPES
# --------------------------------------------------

clean_sales_records = []

for row in sales_records:
    sale_id = int(row["sale_id"])
    units_sold = int(row["units_sold"])
    unit_price = float(row["unit_price"])
    total_sales = units_sold * unit_price

    clean_record = {
        "sale_id": sale_id,
        "date": row["date"],
        "product": row["product"],
        "category": row["category"],
        "region": row["region"],
        "units_sold": units_sold,
        "unit_price": unit_price,
        "total_sales": total_sales
    }

    clean_sales_records.append(clean_record)


# --------------------------------------------------
# STEP 4: CALCULATE SUMMARY INFORMATION
# --------------------------------------------------

total_units = sum(
    record["units_sold"]
    for record in clean_sales_records
)

total_revenue = sum(
    record["total_sales"]
    for record in clean_sales_records
)


# --------------------------------------------------
# STEP 5: CREATE AN API-STYLE JSON PAYLOAD
# --------------------------------------------------

api_payload = {
    "report_name": "Monthly Sales Report",
    "report_month": "June 2026",
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "record_count": len(clean_sales_records),
    "summary": {
        "total_units_sold": total_units,
        "total_revenue": round(total_revenue, 2)
    },
    "sales": clean_sales_records
}


# --------------------------------------------------
# STEP 6: WRITE THE DATA TO JSON
# --------------------------------------------------

with open("sales_api_payload.json", "w") as json_file:
    json.dump(
        api_payload,
        json_file,
        indent=4
    )

print("sales_api_payload.json created successfully!")


# --------------------------------------------------
# STEP 7: READ THE JSON FILE BACK INTO PYTHON
# --------------------------------------------------

with open("sales_api_payload.json", "r") as json_file:
    loaded_payload = json.load(json_file)


print("\nAPI Payload Summary")
print("-------------------")
print(f"Report: {loaded_payload['report_name']}")
print(f"Month: {loaded_payload['report_month']}")
print(f"Records: {loaded_payload['record_count']}")
print(
    f"Total units sold: "
    f"{loaded_payload['summary']['total_units_sold']}"
)
print(
    f"Total revenue: "
    f"${loaded_payload['summary']['total_revenue']:,.2f}"
)