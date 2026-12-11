@echo off
rem Double-click to open the Lean Six Sigma Black Belt knowledge graph.
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  python explore.py %*
) else (
  py -3 explore.py %*
)
if errorlevel 1 pause
