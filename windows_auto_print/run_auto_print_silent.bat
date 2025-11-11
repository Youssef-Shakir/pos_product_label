@echo off
REM Auto Label Printer Launcher (Silent Mode)
REM Runs in background without showing a window

cd /d "%~dp0"

REM Run in silent mode using pythonw.exe (no console window)
start /B pythonw auto_print_labels.py

REM Create a flag file to indicate it's running
echo Running > .auto_print_running

exit
