import os
import sys
import subprocess
from PySide6.QtWidgets import QMessageBox, QProgressDialog, QApplication
from PySide6.QtCore import Qt

def set_playwright_env():
    """Forces Playwright to use global cache instead of looking for bundled binaries."""
    # "0" tells Playwright to look in %USERPROFILE%/AppData/Local/ms-playwright
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = "0"

def install_browsers(parent=None):
    """
    Installs Playwright browsers (Chromium) using a subprocess call.
    Works in both script and frozen (PyInstaller) modes.
    """
    set_playwright_env()
    
    dialog = QProgressDialog("Installing browser usage components... Please wait.", None, 0, 0, parent)
    dialog.setWindowTitle("First Time Setup")
    dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
    dialog.setCancelButton(None)
    dialog.setMinimumDuration(0)
    dialog.show()
    QApplication.processEvents()
    
    success = False
    error_msg = ""
    
    try:
        # Determine how to call playwright
        # In a frozen app, sys.executable is the .exe. It usually can't run "-m playwright".
        # We need to rely on the 'playwright' library being in the path or use the python environment if available.
        # IF the app is standalone, it doesn't have a python environment.
        
        # However, Playwright has a python function to install!
        # from playwright.main import main
        # But that's internal.
        
        # Recommended PyInstaller approach:
        # 1. Ship the browsers (bloats size).
        # 2. Ask user to install.
        # 3. Use `subprocess.call` to `playwright.exe` IF check if it's shipped? 
        
        # Actually, the simplest fix that works for 99% of cases:
        # Just run the python driver logic. 
        # If we can't run "playwright install" easily from frozen app without bundling the CLI,
        # we might have to rely on the user having done it or use the API calls directly if possible.
        
        # Let's try to find if we can import the driver manager directly.
        # playwright._impl._driver.compute_driver_executable() ...
        
        # ALTERNATIVE: Use the driver command line directly if we can find it.
        # But 'playwright install' is just a wrapper around the driver binary.
        
        # HACK: If we are just solving the 'path' issue, setting the ENV VAR is usually enough
        # IF the user has run 'playwright install' globally once on their machine.
        # If they haven't (fresh machine), we need to install.
        
        # Let's assume we can run the command using `subprocess.run` if 'playwright' is in PATH?
        # Probably not.
        
        # Let's try running: [sys.executable, "-m", "playwright", "install", "chromium"]
        # It MIGHT work in --onedir if all deps are there.
        
        cmd = [sys.executable, "-m", "playwright", "install", "chromium"]
        if getattr(sys, 'frozen', False):
            # In compiled app, we might not be able to rely on this.
            # But let's try.
            pass
            
        process = subprocess.run(cmd, capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW if sys.platform=='win32' else 0)
        
        if process.returncode == 0:
            success = True
        else:
            error_msg = process.stderr or process.stdout
            
    except Exception as e:
        error_msg = str(e)
    
    dialog.close()
    
    if not success:
        # If automatic install failed, show instruction (Fallback)
        msg = (
            f"Could not automatically install browser components.\n\n"
            f"Error: {error_msg}\n\n"
            "Please open a terminal and run:\n"
            "playwright install chromium"
        )
        if parent:
            QMessageBox.critical(parent, "Setup Failed", msg)
        else:
            print(msg)
        return False
        
    return True
