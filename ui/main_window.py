import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QPushButton, QLabel, QFileDialog, 
                               QTableWidget, QTableWidgetItem, QHeaderView, 
                               QProgressBar, QTextEdit, QSplitter, QMessageBox)
from PySide6.QtCore import Qt, Slot, QTimer
from PySide6.QtGui import QColor

from core.excel_parser import parse_excel
from core.test_runner import TestRunnerWorker
from core.models import TestResult

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Excel Automation Tool")
        self.resize(1000, 700)
        
        # State
        self.excel_path = None
        self.test_cases = []
        self.runner = None
        
        # UI Setup
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        
        # --- Top Control Panel ---
        control_layout = QHBoxLayout()
        
        self.lbl_file = QLabel("No file selected")
        self.btn_select = QPushButton("Select Excel File")
        self.btn_select.clicked.connect(self.select_file)
        
        self.btn_run = QPushButton("Run Tests")
        self.btn_run.clicked.connect(self.run_tests)
        self.btn_run.setEnabled(False)
        
        control_layout.addWidget(self.btn_select)
        control_layout.addWidget(self.lbl_file)
        control_layout.addStretch()
        control_layout.addWidget(self.btn_run)
        
        main_layout.addLayout(control_layout)
        
        # --- Progress Bar ---
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)
        
        self.lbl_status = QLabel("Ready")
        main_layout.addWidget(self.lbl_status)
        
        # --- Main Content (Splitter) ---
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left: Results Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Test Name", "Status", "Duration (s)", "Error"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.selectionModel().selectionChanged.connect(self.on_table_selection)
        splitter.addWidget(self.table)
        
        # Right: Details
        details_widget = QWidget()
        details_layout = QVBoxLayout(details_widget)
        
        details_layout.addWidget(QLabel("<b>Log / Error Details:</b>"))
        self.txt_logs = QTextEdit()
        self.txt_logs.setReadOnly(True)
        details_layout.addWidget(self.txt_logs)
        
        details_layout.addWidget(QLabel("<b>Screenshot Path:</b>"))
        self.txt_screenshot = QTextEdit()
        self.txt_screenshot.setMaximumHeight(60)
        self.txt_screenshot.setReadOnly(True)
        details_layout.addWidget(self.txt_screenshot)
        
        splitter.addWidget(details_widget)
        
        # Set splitter sizes (60% table, 40% details)
        splitter.setSizes([600, 400])
        
        main_layout.addWidget(splitter)

    @Slot()
    def select_file(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Select Excel File", "", "Excel Files (*.xlsx *.xls)")
        if filename:
            self.excel_path = filename
            self.lbl_file.setText(os.path.basename(filename))
            self.load_test_cases()

    def load_test_cases(self):
        try:
            self.test_cases = parse_excel(self.excel_path)
            self.table.setRowCount(0)
            self.btn_run.setEnabled(True)
            self.lbl_status.setText(f"Loaded {len(self.test_cases)} test cases.")
            self.btn_run.setText(f"Run {len(self.test_cases)} Tests")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to parse Excel:\n{e}")
            self.btn_run.setEnabled(False)

    @Slot()
    def run_tests(self):
        if not self.test_cases:
            return

        # Safety-net: verify browser is available before starting
        from automation.installer import check_browser_installed, install_browsers
        if not check_browser_installed():
            reply = QMessageBox.question(
                self,
                "Browser Not Found",
                "Chromium browser is not installed.\n"
                "Would you like to install it now?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if reply == QMessageBox.StandardButton.Yes:
                if not install_browsers(parent=self):
                    return
            else:
                return

        # UI Reset
        self.table.setRowCount(0)
        self.txt_logs.clear()
        self.txt_screenshot.clear()
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.btn_run.setEnabled(False)
        self.btn_select.setEnabled(False)
        
        # Pre-fill table with pending
        self.table.setRowCount(len(self.test_cases))
        for i, test in enumerate(self.test_cases):
            self.table.setItem(i, 0, QTableWidgetItem(test.name))
            self.table.setItem(i, 1, QTableWidgetItem("PENDING"))
            self.table.setItem(i, 2, QTableWidgetItem("-"))
            self.table.setItem(i, 3, QTableWidgetItem(""))
            
        # Start Worker
        output_dir = os.path.join(os.getcwd(), "results")
        self.runner = TestRunnerWorker(self.test_cases, output_dir)
        self.runner.progress_update.connect(self.on_progress)
        self.runner.test_finished.connect(self.on_test_finished)
        self.runner.all_finished.connect(self.on_all_finished)
        self.runner.error_occurred.connect(self.on_runner_error)
        self.runner.start()

    @Slot(int, int, str)
    def on_progress(self, current, total, message):
        self.progress_bar.setMaximum(total)
        self.progress_bar.setValue(current)
        self.lbl_status.setText(message)

    @Slot(TestResult)
    def on_test_finished(self, result: TestResult):
        # Find row by test name (simplification, assuming unique names or order matches)
        # Better: use index matching if order is preserved.
        # Since we iterate in order in runner, we can match by name, but duplicates are tricky.
        # Let's simple scan for the first row with this name that is PENDING.
        row = -1
        for i in range(self.table.rowCount()):
            name_item = self.table.item(i, 0)
            status_item = self.table.item(i, 1)
            if name_item.text() == result.test_name and status_item.text() == "PENDING":
                row = i
                break
        
        if row != -1:
            status_item = QTableWidgetItem(result.status)
            if result.status == "PASS":
                status_item.setForeground(QColor("green"))
            else:
                status_item.setForeground(QColor("red"))
            
            self.table.setItem(row, 1, status_item)
            self.table.setItem(row, 2, QTableWidgetItem(f"{result.duration:.2f}s"))
            self.table.setItem(row, 3, QTableWidgetItem(result.error_message or ""))
            
            # Store result object in the item for details view
            # QTableWidgetItem doesn't hold arbitrary data easily without user roles.
            # Let's use UserRole
            status_item.setData(Qt.ItemDataRole.UserRole, result)

    @Slot(str)
    def on_all_finished(self, path):
        self.progress_bar.setVisible(False)
        self.lbl_status.setText(f"Finished! Results saved to: {path}")
        self.btn_run.setEnabled(True)
        self.btn_select.setEnabled(True)
        QMessageBox.information(self, "Done", "All tests completed.")

    @Slot(str)
    def on_runner_error(self, error):
        self.progress_bar.setVisible(False)
        self.lbl_status.setText("Error occurred")
        self.btn_run.setEnabled(True)
        self.btn_select.setEnabled(True)
        QMessageBox.critical(self, "Runner Error", error)

    @Slot()
    def on_table_selection(self):
        indexes = self.table.selectionModel().selectedRows()
        if not indexes:
            return
            
        row = indexes[0].row()
        status_item = self.table.item(row, 1)
        result: TestResult = status_item.data(Qt.ItemDataRole.UserRole)
        
        if result:
            log_text = ""
            if result.error_message:
                log_text += f"ERROR:\n{result.error_message}\n\n"
            if result.logs:
                log_text += "LOGS:\n" + "\n".join(result.logs)
                
            self.txt_logs.setText(log_text)
            self.txt_screenshot.setText(result.screenshot_path or "No screenshot")
        else:
            self.txt_logs.clear()
            self.txt_screenshot.clear()
