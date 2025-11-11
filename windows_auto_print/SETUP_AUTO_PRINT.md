# Auto Label Printer Setup Guide

Automatically print product labels from your Downloads folder to your label printer.

## Quick Setup (Windows)

### Step 1: Install Python Requirements

Open Command Prompt or PowerShell and run:

```bash
pip install watchdog pywin32
```

### Step 2: Configure the Script

Edit `auto_print_labels.py` and change these settings:

```python
# Line 16 - Change if your downloads folder is elsewhere
DOWNLOADS_FOLDER = str(Path.home() / "Downloads")

# Line 17 - Change if your labels have a different prefix
FILE_PREFIX = "Product Label"

# Line 18 - Set your label printer name (see Step 3)
PRINTER_NAME = None  # Or "Your Printer Name Here"

# Line 19 - Delete PDFs after printing?
DELETE_AFTER_PRINT = True

# Line 20 - Wait time after file appears (seconds)
PRINT_DELAY = 2
```

### Step 3: Find Your Printer Name

Run the script once to see available printers:

```bash
python auto_print_labels.py
```

You'll see a list like:
```
Available printers:
  1. Microsoft Print to PDF
  2. Zebra ZD420 (DEFAULT)
  3. DYMO LabelWriter 450
```

Copy your label printer name exactly and set it in the script:
```python
PRINTER_NAME = "Zebra ZD420"  # Use your exact printer name
```

### Step 4: Test the Script

1. Run the script:
   ```bash
   python auto_print_labels.py
   ```

2. Download a label from your POS system

3. The script should automatically detect and print it

4. Press `Ctrl+C` to stop the script

### Step 5: Run on Windows Startup (Optional)

**Option A: Using Task Scheduler (Recommended)**

1. Press `Win + R`, type `taskschd.msc`, press Enter
2. Click "Create Basic Task"
3. Name: "Auto Print Labels"
4. Trigger: "When I log on"
5. Action: "Start a program"
6. Program/script: `pythonw.exe` (silent mode)
7. Add arguments: `"F:\odoo17\addons\pos_product_label\windows_auto_print\auto_print_labels.py"`
8. Start in: `F:\odoo17\addons\pos_product_label\windows_auto_print`
9. Finish and test by restarting your computer

**Option B: Using Startup Folder**

1. Press `Win + R`, type `shell:startup`, press Enter
2. Create a shortcut to `run_auto_print.bat` (see below)
3. Restart your computer to test

## Troubleshooting

### Script not detecting files
- Increase `PRINT_DELAY` to 5 seconds
- Check if downloads folder path is correct
- Check if filename prefix matches exactly

### Printer not working
- Make sure printer name is exactly as shown (case-sensitive)
- Set `PRINTER_NAME = None` to use default printer
- Check if printer is online and has paper/labels

### Files not deleting
- Set `DELETE_AFTER_PRINT = True`
- Make sure file isn't locked by another program
- Increase sleep time before deletion (line 90)

### Script crashes
- Run in Command Prompt (not pythonw) to see errors
- Check Python and pip are up to date
- Reinstall dependencies: `pip install --upgrade watchdog pywin32`

## Advanced Configuration

### Print to multiple printers
Modify the `print_label` method to loop through multiple printers:

```python
PRINTERS = ["Zebra Printer 1", "Zebra Printer 2"]

for printer in PRINTERS:
    win32api.ShellExecute(0, "print", filepath, f'/d:"{printer}"', ".", 0)
```

### Filter by specific label types
Add more filtering logic:

```python
if "barcode" in filename.lower():
    printer = "Barcode Printer"
elif "receipt" in filename.lower():
    printer = "Receipt Printer"
```

### Move files instead of deleting
```python
import shutil
archive_folder = "C:/PrintedLabels"
shutil.move(filepath, os.path.join(archive_folder, filename))
```

## Uninstall

1. Stop the script (Ctrl+C)
2. Remove from Task Scheduler or Startup folder
3. Delete the script files
4. (Optional) Uninstall Python packages: `pip uninstall watchdog pywin32`
