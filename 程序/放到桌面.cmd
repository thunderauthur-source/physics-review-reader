@echo off
echo Repairing desktop shortcut...
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0fix_desktop_icon.ps1"
echo.
pause
