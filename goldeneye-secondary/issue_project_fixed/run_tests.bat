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
echo   - 2-4 PASSING tests: Basic functionality works
echo   - 4-5 FAILING tests: Security vulnerabilities exposed
echo.

python -m pytest tests/ -v --tb=short

echo.
echo ========================================
echo Test execution completed!
echo.
echo If you see FAILED tests in test_security.py,
echo those are the INTENTIONAL vulnerabilities.
echo.
echo See KNOWN_ISSUE.md for details.
echo ========================================
pause
