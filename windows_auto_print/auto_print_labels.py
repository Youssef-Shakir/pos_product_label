"""
Auto-print Product Labels from Downloads Folder
Monitors downloads folder and automatically prints PDFs starting with "Product Label"
"""

import os
import time
import win32print
import win32api
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Configuration
DOWNLOADS_FOLDER = str(Path.home() / "Downloads")
FILE_PREFIX = "Product Label"
PRINTER_NAME = "POS-80C"  # Set to None to use default printer, or specify: "Your Label Printer Name"
DELETE_AFTER_PRINT = False  # Set to False to keep the PDF after printing
PRINT_DELAY = 2  # Wait 2 seconds after file creation to ensure download is complete


class LabelPrintHandler(FileSystemEventHandler):
    """Handles file creation events in downloads folder"""

    def __init__(self):
        self.printed_files = set()  # Track already printed files

    def on_created(self, event):
        """Called when a new file is created"""
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        # Check if file matches our criteria
        if filename.startswith(FILE_PREFIX) and filename.lower().endswith('.pdf'):
            if filepath not in self.printed_files:
                print(f"Detected new label: {filename}")
                self.print_label(filepath)
                self.printed_files.add(filepath)

    def on_modified(self, event):
        """Called when a file is modified (handles browser downloads completing)"""
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        # Check if file matches our criteria and hasn't been printed yet
        if filename.startswith(FILE_PREFIX) and filename.lower().endswith('.pdf'):
            if filepath not in self.printed_files:
                print(f"Detected completed download: {filename}")
                self.print_label(filepath)
                self.printed_files.add(filepath)

    def print_label(self, filepath):
        """Print the PDF file"""
        try:
            # Wait for file to be completely written
            time.sleep(PRINT_DELAY)

            # Check if file exists and has content
            if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
                print(f"File not ready yet: {filepath}")
                return

            # Get printer name
            if PRINTER_NAME:
                printer = PRINTER_NAME
            else:
                printer = win32print.GetDefaultPrinter()

            print(f"Printing to: {printer}")

            # Print using Windows default PDF handler
            win32api.ShellExecute(
                0,
                "print",
                filepath,
                f'/d:"{printer}"',
                ".",
                0
            )

            print(f"✓ Sent to printer: {os.path.basename(filepath)}")

            # Delete file after printing if configured
            if DELETE_AFTER_PRINT:
                time.sleep(5)  # Wait for print job to be queued
                try:
                    os.remove(filepath)
                    print(f"✓ Deleted: {os.path.basename(filepath)}")
                except Exception as e:
                    print(f"Could not delete file: {e}")

        except Exception as e:
            print(f"✗ Error printing {os.path.basename(filepath)}: {e}")


def list_printers():
    """List all available printers"""
    print("\nAvailable printers:")
    printers = [printer[2] for printer in win32print.EnumPrinters(2)]
    for i, printer in enumerate(printers, 1):
        default = " (DEFAULT)" if printer == win32print.GetDefaultPrinter() else ""
        print(f"  {i}. {printer}{default}")
    print()


def main():
    print("=" * 60)
    print("Auto Label Printer - Monitoring Downloads Folder")
    print("=" * 60)
    print(f"Folder: {DOWNLOADS_FOLDER}")
    print(f"Looking for files starting with: '{FILE_PREFIX}'")
    print(f"Delete after print: {DELETE_AFTER_PRINT}")

    list_printers()

    if PRINTER_NAME:
        print(f"Using printer: {PRINTER_NAME}\n")
    else:
        print(f"Using default printer: {win32print.GetDefaultPrinter()}\n")

    # Create event handler and observer
    event_handler = LabelPrintHandler()
    observer = Observer()
    observer.schedule(event_handler, DOWNLOADS_FOLDER, recursive=False)
    observer.start()

    print("✓ Monitoring started. Press Ctrl+C to stop.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nStopping monitor...")
        observer.stop()

    observer.join()
    print("Monitor stopped.")


if __name__ == "__main__":
    main()
