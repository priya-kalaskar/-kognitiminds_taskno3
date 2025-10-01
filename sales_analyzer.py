import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF

# ---------- STEP 1: Load Data ----------
# Make sure your sales_data.csv has columns: Date, Customer, Revenue
df = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# ---------- STEP 2: Data Analysis ----------
# Total revenue
total_revenue = df["Revenue"].sum()

# Monthly revenue trend
df["Month"] = df["Date"].dt.to_period("M")
monthly_revenue = df.groupby("Month")["Revenue"].sum()

# Top 5 customers
top_customers = df.groupby("Customer")["Revenue"].sum().nlargest(5)

# ---------- STEP 3: Visualization ----------
plt.figure(figsize=(10, 5))

# Line chart for monthly revenue
plt.plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker="o", label="Monthly Revenue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()

# Bar chart for Top 5 customers
top_customers.plot(kind="bar", figsize=(8, 5), color="skyblue")
plt.title("Top 5 Customers by Revenue")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("top_customers.png")
plt.show()

# ---------- STEP 4: Export to Excel ----------
with pd.ExcelWriter("sales_report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Raw Data", index=False)
    monthly_revenue.to_excel(writer, sheet_name="Monthly Revenue")
    top_customers.to_excel(writer, sheet_name="Top Customers")

# ---------- STEP 5: Export to PDF ----------
pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", "B", 16)
pdf.cell(200, 10, "Sales Analysis Report", ln=True, align="C")

pdf.set_font("Arial", size=12)
pdf.ln(10)
pdf.cell(200, 10, f"Total Revenue: {total_revenue}", ln=True)

pdf.ln(10)
pdf.cell(200, 10, "Monthly Revenue Trend:", ln=True)
pdf.image("monthly_revenue.png", x=10, w=180)

pdf.ln(85)
pdf.cell(200, 10, "Top 5 Customers:", ln=True)
pdf.image("top_customers.png", x=10, w=180)

pdf.output("sales_report.pdf")

print("✅ Report generated: sales_report.xlsx & sales_report.pdf")
