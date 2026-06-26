@echo off
chcp 65001 > nul

set "SCRIPT_DIR=%~dp0"

set "PROJECT_ROOT=."

set "VIRTUAL_ENV=%SCRIPT_DIR%\..\venvWin"

call "%VIRTUAL_ENV%\Scripts\activate"

echo Current directory: %CD%
echo VIRTUAL_ENV: %VIRTUAL_ENV%

cd /d "%SCRIPT_DIR%\..\pythonTest1"

echo Current directory: %CD%

python.exe -m locust -f testcase\protocol_test\protocol_test1.py --web-port 8089 --web-host 127.0.0.1
