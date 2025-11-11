@echo off
REM Stop Auto Label Printer
REM Kills all running instances of the auto print script

echo Stopping Auto Label Printer...

REM Kill all pythonw.exe processes running the script
taskkill /F /IM pythonw.exe /FI "WINDOWTITLE eq auto_print_labels.py" 2>nul

REM Also try killing python.exe instances
taskkill /F /IM python.exe /FI "WINDOWTITLE eq auto_print_labels.py" 2>nul

REM Remove running flag
del .auto_print_running 2>nul

echo.
echo Auto Label Printer stopped.
echo.
pause
