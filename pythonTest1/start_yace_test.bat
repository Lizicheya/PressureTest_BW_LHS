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

python.exe -m locust -f testcase\yace_test\test_single_recruit.py --web-port 8089 --web-host 127.0.0.1
