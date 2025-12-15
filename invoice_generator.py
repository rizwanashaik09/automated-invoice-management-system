from fpdf import FPDF
from datetime import datetime
import csv
import os

# ---------------- PDF CLASS ----------------
class InvoicePDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 32)
        self.cell(0, 15, "Invoice", ln=True, align="R")
        self.ln(10)

# ---------------- USER INPUT ----------------
def get_user_data():
    print("\n--- CUSTOMER DETAILS ---")
    customer_name = input("Customer Name: ")
    customer_address = input("Customer Address: ")
    customer_phone = input("Customer Phone: ")

    print("\n--- ITEM DETAILS ---")
    items = []
    count = int(input("How many items? "))

    for i in range(count):
        print(f"\nItem {i + 1}")
        name = input("Item Name: ")
        qty = int(input("Quantity: "))
        price = float(input("Price per unit: "))
        total = qty * price

        items.append({
            "name": name,
            "qty": qty,
            "price": price,
            "total": total
        })

    tax_rate = float(input("\nEnter tax percentage (example: 18): "))

    return customer_name, customer_address, customer_phone, items, tax_rate

# ---------------- SAVE HISTORY ----------------
def save_invoice_history(invoice_no, customer_name, total_amount):
    file_exists = os.path.isfile("invoice_history.csv")

    with open("invoice_history.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Invoice No", "Date", "Customer Name", "Total Amount"])

        writer.writerow([
            invoice_no,
            datetime.now().strftime("%d-%m-%Y"),
            customer_name,
            f"{total_amount:.2f}"
        ])

# ---------------- PDF GENERATION ----------------
def generate_invoice_pdf(data):
    pdf = InvoicePDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    invoice_no = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}"

    # Date & Invoice No
    pdf.set_font("Arial", size=10)
    pdf.set_xy(10, 15)
    pdf.cell(0, 6, datetime.now().strftime("%d %B %Y"), ln=True)
    pdf.cell(0, 6, f"Invoice No. {invoice_no}", ln=True)
    pdf.ln(15)

    # Bill To
    pdf.set_font("Arial", "B", 11)
    pdf.cell(0, 8, "BILL TO:", ln=True)
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 6, data["customer_name"], ln=True)
    pdf.cell(0, 6, data["customer_address"], ln=True)
    pdf.cell(0, 6, data["customer_phone"], ln=True)
    pdf.ln(10)

    # Table Header
    pdf.set_font("Arial", "B", 10)
    pdf.cell(90, 8, "DESCRIPTION")
    pdf.cell(40, 8, "PRICE", align="R")
    pdf.cell(40, 8, "SUBTOTAL", align="R", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)

    # Items
    pdf.set_font("Arial", size=10)
    for item in data["items"]:
        pdf.cell(90, 8, f"{item['qty']}x {item['name']}")
        pdf.cell(40, 8, f"${item['price']:.2f}", align="R")
        pdf.cell(40, 8, f"${item['total']:.2f}", align="R", ln=True)

    subtotal = sum(item["total"] for item in data["items"])
    tax = subtotal * data["tax_rate"] / 100
    total = subtotal + tax

    pdf.ln(10)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)

    # Totals
    pdf.set_font("Arial", "B", 10)
    pdf.cell(90, 8, "SUBTOTAL")
    pdf.cell(40, 8, "")
    pdf.cell(40, 8, f"${subtotal:.2f}", align="R", ln=True)

    pdf.cell(90, 8, f"TAX ({data['tax_rate']}%)")
    pdf.cell(40, 8, "")
    pdf.cell(40, 8, f"${tax:.2f}", align="R", ln=True)

    pdf.cell(90, 8, "TOTAL")
    pdf.cell(40, 8, "")
    pdf.cell(40, 8, f"${total:.2f}", align="R", ln=True)

    pdf.output("Professional_Invoice.pdf")
    save_invoice_history(invoice_no, data["customer_name"], total)

    print("\n✅ Invoice generated successfully")
    print("📄 PDF created: Professional_Invoice.pdf")
    print("📁 Invoice saved to invoice_history.csv")

# ---------------- MAIN ----------------
def main():
    name, address, phone, items, tax_rate = get_user_data()

    data = {
        "customer_name": name,
        "customer_address": address,
        "customer_phone": phone,
        "items": items,
        "tax_rate": tax_rate
    }

    generate_invoice_pdf(data)

if __name__ == "__main__":
    main()