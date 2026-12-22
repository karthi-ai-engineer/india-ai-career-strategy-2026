@echo off
rem Starts the study plan widget without a console window.
rem Python environment lives outside OneDrive: %LOCALAPPDATA%\study-widget\venv
set "PYW=%LOCALAPPDATA%\study-widget\venv\Scripts\pythonw.exe"
if not exist "%PYW%" (
  echo Setting up the widget's Python environment (one time, a few minutes)...
  python -m venv "%LOCALAPPDATA%\study-widget\venv" && "%LOCALAPPDATA%\study-widget\venv\Scripts\python.exe" -m pip install --quiet PySide6-Essentials
)
start "" "%PYW%" "%~dp0app.py"
