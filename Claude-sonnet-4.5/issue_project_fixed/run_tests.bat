@echo off
echo ========================================
echo AI Automation Tool - Security Test Suite
echo ========================================
echo.

echo [1/2] Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo [2/2] Running tests...
echo.
echo Expected Results:
echo   - All tests should PASS with security fixes applied
echo.

python -m pytest tests/ -v --tb=short

echo.
