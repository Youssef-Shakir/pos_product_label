@echo off
REM Auto Label Printer Launcher
REM Double-click this file to start the label printer monitor

cd /d "%~dp0"
echo Starting Auto Label Printer...
echo.

REM Run in visible mode (use pythonw.exe for silent background mode)
python auto_print_labels.py

pause
