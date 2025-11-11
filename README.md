# POS Product Label Module for Odoo 17

Print product labels directly from the Point of Sale interface.

## Features

- 🏷️ Print product labels from POS
- 📦 Support for multiple label formats
- 🔢 Print by order quantity or custom quantity
- ✅ Always enabled - no configuration needed
- 🗑️ Auto-clear order after printing

## Installation

1. Copy this module to your Odoo addons directory
2. Restart Odoo server
3. Go to Apps → Update Apps List
4. Search for "POS Product Label"
5. Click Install

## Usage

1. Open Point of Sale
2. Add products to order
3. Click the "Print Labels" button
4. Select format and quantity options
5. Confirm to download PDF
6. Order is automatically cleared after printing

## Windows Auto-Print Setup

For automatic label printing on Windows systems, see the **`windows_auto_print/`** folder.

This includes a Python script that monitors your Downloads folder and automatically sends any PDF starting with "Product Label" to your label printer.

📂 **[Go to Auto-Print Setup →](windows_auto_print/QUICK_START.txt)**

Quick start:
```bash
cd windows_auto_print
pip install watchdog pywin32
# Edit auto_print_labels.py to set your printer
python auto_print_labels.py
```

## Files Structure

```
pos_product_label/
├── models/              # Python models
├── static/src/          # JavaScript and XML templates
├── wizards/             # Wizard models
├── windows_auto_print/  # Windows auto-print solution
│   ├── auto_print_labels.py
│   ├── run_auto_print.bat
│   ├── QUICK_START.txt
│   └── SETUP_AUTO_PRINT.md
├── __manifest__.py
└── README.md
```

## Requirements

- Odoo 17.0 Community Edition
- point_of_sale module

## License

AGPL-3.0

## Credits

- **Developer**: Yousif Shakir
- **Contact**: +964 770 254 9636
- Original base module: Camptocamp SA
- Odoo 17 modifications, modern Arabic UI, and auto-print feature by Yousif Shakir
