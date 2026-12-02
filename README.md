# Telecom Data Bundle & Billing CLI 🇬🇲

A Python command-line billing tool that sanitizes messy customer input, calculates mobile data bundle costs with VAT in Gambian Dalasi (GMD), and generates formatted point-of-sale receipts.

## Features
- **Input Sanitization:** Cleans extra whitespace, inconsistent capitalization, and formatting symbols (`-`, `(`, `)`) from customer names and phone numbers.
- **Accurate Currency Math:** Calculates subtotals and 15% VAT using `round()` and `:.2f` formatting for exact 2-decimal GMD totals.
- **Formatted CLI Receipt:** Outputs a clean, structured transaction receipt using Python f-strings.

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com mutarrj493-byte /telecom-billing-cli.git
   ```
2. Navigate into the project folder:
   ```bash
   cd telecom-billing-cli
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Example Output
```text
========================================
     GAMBIA TELECOM DATA RECEIPT
========================================
Customer : Lamin Jallow
Phone    : +2207771234
Bundle   : 3 GB @ GMD 50.00/GB
----------------------------------------
Subtotal : GMD 150.00
VAT (15%): GMD 22.50
TOTAL    : GMD 172.50
========================================
  Thank you for topping up with us!
========================================
```

## Planned Upgrades
- [ ] Input validation (`if/else`) to catch invalid phone numbers or non-numeric GB entries
- [ ] Telecom network detection (Africell, QCell, Comium) based on `+220` prefixes
- [ ] Save transaction history to a MySQL database
