import sys
import os

# 1. Force global browser path BEFORE other imports load Playwright
# "0" tells Playwright to look in %USERPROFILE%/AppData/Local/ms-playwright
os.environ["PLAYWRIGHT_BROWSERS_PATH"] = "0"

from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
# Installer import no longer needed for env var, but kept for future check logic
from automation.installer import set_playwright_env

def main():
    # Calling it again is harmless, but the top-level set is what matters
    set_playwright_env()
    
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
