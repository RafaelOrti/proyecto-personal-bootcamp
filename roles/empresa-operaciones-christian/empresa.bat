@echo off
rem Punto de entrada en Windows: empresa -h  o  empresa web
cd /d "%~dp0"
".venv\Scripts\python.exe" -m tools.empresa %*
