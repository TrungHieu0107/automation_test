import os
import sys
import subprocess
from PySide6.QtWidgets import QMessageBox, QProgressDialog, QApplication
from PySide6.QtCore import Qt


def set_playwright_env():
    """
    Ensures PLAYWRIGHT_BROWSERS_PATH is NOT overridden, so Playwright
    uses its default location: %LOCALAPPDATA%/ms-playwright on Windows.
    """
    os.environ.pop("PLAYWRIGHT_BROWSERS_PATH", None)


def check_browser_installed() -> bool:
    """
    Returns True if a Playwright Chromium browser is installed in the
    default location (%LOCALAPPDATA%\\ms-playwright).
    """
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    if not local_app_data:
        return False

    ms_pw_dir = os.path.join(local_app_data, "ms-playwright")
    if not os.path.isdir(ms_pw_dir):
        return False

    for entry in os.listdir(ms_pw_dir):
        if entry.startswith("chromium-"):
            chrome_exe = os.path.join(
                ms_pw_dir, entry, "chrome-win64", "chrome.exe"
            )
            if os.path.isfile(chrome_exe):
                return True
    return False


def install_browsers(parent=None) -> bool:
    """
    Installs Playwright Chromium browser via subprocess.
    Shows a progress dialog. Returns True on success.
    """
    set_playwright_env()

    dialog = QProgressDialog(
        "Downloading Chromium browser... This may take a few minutes.",
        None, 0, 0, parent,
    )
    dialog.setWindowTitle("First-Time Setup")
    dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
    dialog.setCancelButton(None)
    dialog.setMinimumDuration(0)
    dialog.show()
    QApplication.processEvents()

    success = False
    error_msg = ""

    try:
        if getattr(sys, "frozen", False):
            # PyInstaller frozen app: use the bundled Playwright driver directly
            import playwright

            driver_dir = os.path.join(os.path.dirname(playwright.__file__), "driver")
            node_exe = os.path.join(driver_dir, "node.exe")
            cli_js = os.path.join(driver_dir, "package", "cli.js")
            if os.path.isfile(node_exe) and os.path.isfile(cli_js):
                cmd = [node_exe, cli_js, "install", "chromium"]
            else:
                raise FileNotFoundError(
                    "Playwright driver not found in frozen bundle. "
                    "Please run 'playwright install chromium' manually."
                )
        else:
            cmd = [sys.executable, "-m", "playwright", "install", "chromium"]

        process = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300,
            creationflags=(
                subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            ),
        )

        if process.returncode == 0:
            success = True
        else:
            error_msg = process.stderr or process.stdout

    except subprocess.TimeoutExpired:
        error_msg = "Browser download timed out after 5 minutes."
    except Exception as e:
        error_msg = str(e)

    dialog.close()

    if not success:
        msg = (
            f"Could not automatically install browser components.\n\n"
            f"Error: {error_msg}\n\n"
            "Please open a terminal and run:\n"
            "  playwright install chromium"
        )
        if parent:
            QMessageBox.critical(parent, "Setup Failed", msg)
        else:
            print(msg)
        return False

    return True
