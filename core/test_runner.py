from PySide6.QtCore import QThread, Signal, QObject
from typing import List
import time
import os
import traceback

from core.models import TestCase, TestResult
from automation.browser import BrowserAutomation
from storage.result_store import save_results

class TestRunnerWorker(QThread):
    progress_update = Signal(int, int, str) # current, total, message
    test_finished = Signal(TestResult)
    all_finished = Signal(str) # Path to results
    error_occurred = Signal(str)

    def __init__(self, test_cases: List[TestCase], output_dir: str):
        super().__init__()
        self.test_cases = test_cases
        self.output_dir = output_dir
        self.results = []
        self._is_running = True

    def run(self):
        browser = BrowserAutomation(headless=False) 
        try:
            browser.start()
            total = len(self.test_cases)
            
            for i, test_case in enumerate(self.test_cases):
                if not self._is_running:
                    break

            for i, test_case in enumerate(self.test_cases):
                if not self._is_running:
                    break

                self.progress_update.emit(i+1, total, f"Running {test_case.name}...")
                
                result = TestResult(
                    test_name=test_case.name,
                    status="FAIL",
                    start_time=time.time(),
                    end_time=0.0
                )

                try:
                    for step in test_case.steps:
                        browser.execute_step(step)
                    
                    result.status = "PASS"
                except Exception as e:
                    err_str = str(e)
                    result.error_message = err_str
                    
                    # Detect Playwright missing browser error
                    if "Executable doesn't exist" in err_str or "playwright install" in err_str:
                        # We can't interactively install from a thread easily without blocking/signaling.
                        # For now, we enhance the error message.
                        result.error_message = (
                            "MISSING BROWSER ERROR:\n"
                            "Playwright browsers are not installed or found.\n"
                            "Try running 'playwright install' in cmd."
                        )
                    
                    # Capture screenshot on failure
                    try:
                        screenshot_path = browser.capture_screenshot(test_case.name, self.output_dir)
                        result.screenshot_path = screenshot_path
                    except:
                        pass # verification failed or browser not open
                        
                    result.logs.append(traceback.format_exc())
                finally:
                    result.end_time = time.time()
                    self.results.append(result)
                    self.test_finished.emit(result)

            # Save results
            saved_path = save_results(self.results, self.output_dir)
            self.all_finished.emit(saved_path)

        except Exception as e:
            self.error_occurred.emit(f"Critical Runner Error: {str(e)}\n{traceback.format_exc()}")
        finally:
            browser.stop()

    def stop(self):
        self._is_running = False
