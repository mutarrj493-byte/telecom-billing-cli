# Step 1: Collect raw customer inputs
raw_name = input("Enter customer full name: ")
raw_phone = input("Enter phone number (e.g. +220 777-1234): ")
raw_gb = input("Enter data bundle size in GB: ")

# Step 2: Clean and standardize customer inputs
customer_name = raw_name.strip().title()
clean_phone = (
    raw_phone.strip()
    .replace(" ", "")
    .replace("-", "")
    .replace("(", "")
    .replace(")", "")
)
gb_amount = int(raw_gb.strip())

# Step 3: Billing calculations (in Gambian Dalasi - GMD)
PRICE_PER_GB = 50.00
VAT_RATE = 0.15  # 15% telecom VAT

subtotal = gb_amount * PRICE_PER_GB
vat_amount = round(subtotal * VAT_RATE, 2)
total_cost = round(subtotal + vat_amount, 2)

# Step 4: Display formatted receipt
print("\n" + "=" * 40)
print("     GAMBIA TELECOM DATA RECEIPT")
print("=" * 40)
print(f"Customer : {customer_name}")
print(f"Phone    : {clean_phone}")
print(f"Bundle   : {gb_amount} GB @ GMD {PRICE_PER_GB:.2f}/GB")
print("-" * 40)
print(f"Subtotal : GMD {subtotal:.2f}")
print(f"VAT (15%): GMD {vat_amount:.2f}")
print(f"TOTAL    : GMD {total_cost:.2f}")
print("=" * 40)
print("  Thank you for topping up with us!")
print("=" * 40)
