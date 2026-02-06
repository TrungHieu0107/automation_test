---
trigger: always_on
---

You are a senior Python automation engineer and desktop application architect.

I want you to build a Windows desktop application (.exe) with a UI for a data-driven web test automation tool.

Main requirements:

1. Technology stack:
- Language: Python
- UI: PySide6 or PyQt6
- Automation: Playwright (preferred) or Selenium
- Excel parsing: pandas + openpyxl
- Packaging: PyInstaller

2. Features:
- The app has a UI with:
  - Button to select an Excel file
  - Button to run tests
  - Table to show test results (Pass/Fail, Test Name, Duration, Error)
  - Panel to show test details (logs, error message, screenshot path)
- The Excel file defines test scenarios in rows (data-driven testing).
- The app reads the Excel file, parses test steps, and executes them in the browser.
- During execution, capture:
  - Screenshots on failure
  - Logs
  - Basic execution info (start time, end time, status, error)
- Save results to a local folder (JSON or SQLite + screenshot files).
- After execution, update the UI to show results.

3. Architecture:
- Separate modules:
  - ui/ (UI code)
  - core/ (test runner, excel parser, models)
  - automation/ (playwright/selenium wrapper)
  - storage/ (save/load results)
- Use a worker thread or background task so the UI does not freeze while tests run.

4. Deliverables:
- A runnable Python project structure
- Example Excel format
- Main UI code
- Test runner core logic
- Example Playwright/Selenium wrapper
- Instructions to build to .exe using PyInstaller

5. Code quality:
- Clean, modular, well-commented
- Easy to extend with new actions (click, type, wait, assert, etc.)

Please generate:
- The full project structure
- Key Python files with example implementations
- An example Excel file format
- Step-by-step instructions to run and build the .exe


You are a senior Python automation engineer and desktop application architect.

I want you to generate a complete v1 project for a Windows desktop application that does Excel-driven web test automation and shows results in a UI.

=====================
TECH STACK
=====================
- Language: Python 3.10+
- UI: PySide6 (or PyQt6 if you prefer)
- Automation: Playwright (preferred; Selenium is acceptable if needed)
- Excel parsing: pandas + openpyxl
- Packaging: PyInstaller
- Storage: JSON files (for test results) + folder for screenshots/logs

=====================
PRODUCT GOAL
=====================
Build a desktop tool that:
- Lets user select an Excel file that defines test scenarios
- Reads and parses the Excel file
- Executes the test steps in a browser
- Captures results (pass/fail, error, duration, screenshot on failure, logs)
- Shows results in a UI table
- Lets user click a test case to see details (logs, error, screenshot path)

This is a data-driven testing tool similar to a very lightweight Katalon/TestComplete.

=====================
UI REQUIREMENTS
=====================
Main window should have:
- Button: "Select Excel File"
- Button: "Run Tests"
- Table:
  - Columns: Test Name, Status, Duration, Error
- Detail panel:
  - Shows logs
  - Shows error message
  - Shows screenshot file path (if any)
- Status/progress indicator while tests are running

IMPORTANT:
- Test execution must run in a background thread / worker so the UI does not freeze.

=====================
EXCEL FORMAT (EXAMPLE)
=====================
Assume an Excel sheet like:

| TestName | Step | Action | Selector | Value | Expected |
|----------|------|--------|----------|--------|----------|
| LoginOK  | 1    | open   | url      | https://example.com/login |        |
| LoginOK  | 2    | type   | #user    | admin  |          |
| LoginOK  | 3    | type   | #pass    | 123456 |          |
| LoginOK  | 4    | click  | #submit  |        | dashboard |

Actions to support in v1:
- open
- click
- type
- wait
- assert_text (basic)

=====================
ARCHITECTURE
=====================
Generate a clean, modular project structure:

- ui/
  - main_window.py
- core/
  - excel_parser.py
  - test_runner.py
  - models.py
- automation/
  - browser.py (Playwright or Selenium wrapper)
- storage/
  - result_store.py
- main.py

Responsibilities:
- UI: Only UI logic and displaying data
- core: Parse Excel, orchestrate test execution, produce results
- automation: Low-level browser actions
- storage: Save/load results and paths to screenshots/logs

=====================
FUNCTIONAL REQUIREMENTS
=====================
- Parse Excel into test cases grouped by TestName
- Execute steps in order
- For each test case:
  - Record start time, end time, duration
  - Mark status: PASS or FAIL
  - On failure:
    - Capture screenshot
    - Save error message
- Save results to JSON
- Update UI table after execution

=====================
DELIVERABLES I WANT FROM YOU
=====================
1. Full project folder structure
2. Key Python files with example implementations
3. Example Excel file format (as description or sample table)
4. Instructions:
   - How to create venv
   - How to install dependencies
   - How to run the app
   - How to build .exe using PyInstaller

=====================
CODE QUALITY
=====================
- Clean, readable, well-commented
- Easy to extend with new actions later
- No over-engineering, but not messy
- Prefer clarity over cleverness

=====================
IMPORTANT
=====================
- Generate runnable code (even if some parts are simple or stubbed)
- Focus on making v1 WORK end-to-end:
  Excel → Run → Automate → Save results → Show in UI

Now generate the complete v1 project according to the above.
