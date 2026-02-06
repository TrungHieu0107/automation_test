import sys

from PySide6.QtWidgets import QApplication, QMessageBox
from ui.main_window import MainWindow
from automation.installer import set_playwright_env, check_browser_installed, install_browsers


def main():
    set_playwright_env()

    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # Check if Playwright Chromium browser is installed
    if not check_browser_installed():
        reply = QMessageBox.question(
            None,
            "Browser Not Found",
            "Playwright Chromium browser is not installed.\n\n"
            "Would you like to download and install it now?\n"
            "(This is a one-time setup, ~150 MB download)",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            if not install_browsers():
                sys.exit(1)
        else:
            QMessageBox.warning(
                None,
                "Setup Required",
                "The application requires Chromium to run tests.\n"
                "You can install it later by running:\n"
                "  playwright install chromium",
            )

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
