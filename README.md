# Excel Automation Tool

A desktop application for running data-driven web automation tests defined in Excel.

## Setup

1.  **Create a Virtual Environment**:
    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    playwright install
    ```

## Usage

1.  **Generate Example Data**:
    Run the utility script to create an example Excel file:
    ```bash
    python utils/generate_excel.py
    ```
    This will create `example_tests.xlsx` in the current directory.

2.  **Run the Application**:
    ```bash
    python main.py
    ```

3.  **Run Tests**:
    - Click **Select Excel File** and choose `example_tests.xlsx`.
    - Click **Run Tests**.
    - Watch the progress and results in the table.
    - Click on any row to see logs and screenshot paths in the control panel.
    - Results are saved in the `results/` folder.

## Building Executable

To build a standalone `.exe`:

1.  Install PyInstaller:
    ```bash
    pip install pyinstaller
    ```

2.  Run Build Command:
    ```bash
    pyinstaller --noconfirm --onefile --windowed --name "ExcelAutomationTool" --clean main.py
    ```
    
    *Note: Playwright requires browsers to be installed on the target machine or packaged specifically. For a simple local tool, ensuring `playwright install` is run on the machine is sufficient.*

## Project Structure

- `ui/`: PySide6 UI components.
- `core/`: Application logic (Excel parsing, Test Runner).
- `automation/`: Playwright browser wrapper.
- `storage/`: Result saving logic.
