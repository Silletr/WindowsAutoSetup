from requests import get
from logger import log, setup_logger
from pathlib import Path


_logger = setup_logger("logs/steelseries_gg_installer.log")
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# URL to download SteelSeries GG installer
STEELSERIES_GG_URL = "https://steelseries.com/gg/downloads/latest/windows"
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


def get_installer_url(url: str = STEELSERIES_GG_URL) -> str | None:
    """Returns the direct download URL for SteelSeries GG installer"""
    try:
        log(_logger, "Fetching installer URL for SteelSeries GG...", "info")
        response = get(
            url,
            allow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"},
            stream=True,
            timeout=15,
        )
        log(_logger, f"Response status code: {response.status_code}", "info")
        response.raise_for_status()

        final_url = response.url
        log(_logger, f"Final URL after redirects: {final_url}", "info")
        response.close()

        return final_url
    except Exception as e:
        log(_logger, f"Failed to fetch SteelSeries GG installer URL: {e}", "error")
        return None


def download_file(
    filename: str = "SteelSeries_GG_installer.exe",
    path_to_save: Path | None | str = None,
) -> bool:
    """Downloads the SteelSeries GG installer to the specified path"""
    exe_url = get_installer_url()
    if exe_url is None:
        return False

    log(_logger, f"Downloading SteelSeries GG installer from: {exe_url}", "info")

    default_path_to_save = Path.home() / "AutoWindowsSetup" / filename
    if path_to_save is None:
        path_to_save = default_path_to_save
    path_to_save = Path(path_to_save)
    path_to_save.parent.mkdir(parents=True, exist_ok=True)  # in case the folder doesn't exist yet

    response = get(exe_url, stream=True, timeout=30)
    response.raise_for_status()

    log(_logger, "Downloading SteelSeries GG installer...", "info")
    with open(path_to_save, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    log(_logger, f"✅ Downloaded SteelSeries GG installer to: {path_to_save}", "info")
    return True


if __name__ == "__main__":
    download_file()