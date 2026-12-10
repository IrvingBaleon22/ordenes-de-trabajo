@echo off
REM Append local_settings import to settings.py

echo. >> "core\settings.py"
echo # Load local settings if they exist (for development overrides) >> "core\settings.py"
echo try: >> "core\settings.py"
echo     from .local_settings import * >> "core\settings.py"
echo except ImportError: >> "core\settings.py"
echo     pass >> "core\settings.py"

echo Import added successfully!
pause
