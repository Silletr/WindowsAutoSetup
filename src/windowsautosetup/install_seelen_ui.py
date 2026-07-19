import shutil

from logger import log, setup_logger
from pathlib import Path
import requests
import re

# File to install: Seelen.UI_VERSION_x64_setup.exe
_logger = setup_logger("logs/seelen_ui_installer.log")


username: str = "eythaann"
filename: str = "Seelen.UI_*_x64_setup.exe"
url: str = "https://github.com/eythaann/Seelen-UI/releases/latest/"


#  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def get_latest_seelen_setup_url() -> str | None:
    """Returns direct download URL for x64 setup.exe from latest release"""

    api_url = "https://api.github.com/repos/eythaann/Seelen-UI/releases/latest"
    # api_url = not sensitive to URL, because Github saves all aliases, including old repo names, even if it's gonna be:
    # github.com/Seelen-UI/Seelen-UI

    try:
        responce = requests.get(
            api_url, headers={"Accept": "application/vnd.github.v3+json"}
        )
        responce.raise_for_status()
        data = responce.json()

        # Looking for x64 setup.exe
        for asset in data.get("assets", []):
            name: str = asset["name"]
            if re.fullmatch(r"Seelen\.UI_\d+\.\d+\.\d+_x64-setup\.exe", name):
                return asset["browser_download_url"]

    except requests.RequestException as e:
        log(_logger, f"Failed to fetch latest release: {e}", "error")
        return None
#  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


def download_file(
    filename: str = "Seelen.UI_latest_x64_setup.exe",
    path_to_save: Path | None | str = None,
) -> bool:
    """Downloads the latest Seelen.UI setup.exe to the specified path"""
    if path_to_save is None:
        path_to_save = Path.home() / "AutoWindowsSetup" / filename

    url = get_latest_seelen_setup_url()

    if not url:
        log(_logger, "Didn't find any sources to install!", "error")
        return False
    try:
        save_path = Path(path_to_save)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        log(_logger, f"Downloading: {url}", "info")
        responce = requests.get(url, stream=True)
        responce.raise_for_status()
        #  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        # Downloading to ...
        with open(path_to_save, "wb") as f:
            for chunk in responce.iter_content(chunk_size=8192):
                f.write(chunk)

        log(_logger, f"✅ Downloaded to: {save_path}")
        return True

    except requests.RequestException as e:
        log(_logger, f"Download failed: {e}", "error")
        return False

def backup_files(path_to_seelen: str | Path | None = None, 
                 path_to_backup: str | Path | None = None
) -> bool:
    """Backs up Seelen UI files to the specified backup path"""
    if path_to_seelen is None:
        path_to_seelen = Path("C:/") / "Program Files" / "Seelen" / "Seelen UI"
    if path_to_backup is None:
        path_to_backup = Path.home() / "AutoWindowsSetup" / "Backup" / "Seelen UI"

    try:
        seelen_path = Path(path_to_seelen)
        backup_path = Path(path_to_backup)
        backup_path.mkdir(parents=True, exist_ok=True)

        if not seelen_path.exists():
            log(_logger, f"Seelen UI path does not exist: {seelen_path}", "error")
            return False

        # Copy files from Seelen UI to backup
        for item in seelen_path.iterdir():
            dest = backup_path / item.name
            if item.is_dir():
                shutil.copytree(item, dest, dirs_exist_ok=True)
                log(_logger, f"✅ Backed up directory: {item} to {dest}", "info")
            else:
                shutil.copy2(item, dest)
                log(_logger, f'✅ Backed up file: {item} to {dest}', "info")

        log(_logger, f"✅ Backed up Seelen UI files to: {backup_path}")
        return True

    except Exception as e:
        log(_logger, f"Backup failed: {e}", "error")
        return False