from playwright.sync_api import sync_playwright, Page, Browser
from core.models import TestStep
import time
import os

class BrowserAutomation:
    def __init__(self, headless=False):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None

    def start(self):
        """Starts the browser session."""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()

    def stop(self):
        """Stops the browser session."""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def capture_screenshot(self, test_name: str, output_dir: str) -> str:
        """Captures a screenshot and saves it to the output directory."""
        if not self.page:
            return ""
        
        timestamp = int(time.time())
        filename = f"{test_name}_{timestamp}.png"
        path = os.path.join(output_dir, filename)
        
        # Ensure directory exists
        os.makedirs(output_dir, exist_ok=True)
        
        self.page.screenshot(path=path)
        return path

    def execute_step(self, step: TestStep):
        """Executes a single test step."""
        if not self.page:
            raise RuntimeError("Browser not started")

        action = step.action
        
        if action == 'open':
            if not step.value:
                raise ValueError("URL is required for 'open' action")
            self.page.goto(step.value)
        
        elif action == 'click':
            if not step.selector:
                raise ValueError("Selector is required for 'click' action")
            self.page.click(step.selector)
        
        elif action == 'type':
            if not step.selector:
                raise ValueError("Selector is required for 'type' action")
            self.page.fill(step.selector, step.value or "")
        
        elif action == 'wait':
            try:
                # Default wait is usually in ms for playwright, but users might put seconds.
                # Let's assume seconds if < 60, else ms? 
                # Or just assume seconds as it's common in high level tools.
                # Actually, explicit wait is better. Let's assume seconds.
                seconds = float(step.value or 1.0)
                self.page.wait_for_timeout(seconds * 1000)
            except ValueError:
                pass

        elif action == 'assert_text':
            if not step.selector:
                raise ValueError("Selector is required for 'assert_text'")
            
            # Using inner_text for basic verification
            actual_text = self.page.inner_text(step.selector)
            expected_text = step.expected or ""
            
            if expected_text not in actual_text:
                raise AssertionError(f"Expected text '{expected_text}' not found in '{actual_text}'")
        
        else:
            raise ValueError(f"Unknown action: {action}")
