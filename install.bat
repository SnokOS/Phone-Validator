@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 setup.py %*
    exit /b %errorlevel%
)
where python >nul 2>nul
if %errorlevel%==0 (
    python setup.py %*
    exit /b %errorlevel%
)
echo Python 3.10+ not found.
pause
exit /b 1
