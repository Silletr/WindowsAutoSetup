from requests import get, request
from logger import log, setup_logger
from pathlib import Path


logger = setup_logger("logs/steelseries_gg_installer.log")
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# URL to download SteelSeries GG installer
STEELSERIES_GG_URL = "https://steelseries.com/gg/downloads/latest/windows"
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def take_file_url(url: str = STEELSERIES_GG_URL) -> str | None:
    """Returns the direct download URL for SteelSeries GG installer"""
    try:
        log("Fetch installer URL for SteelSeries GG...", "info")
        response = get(url,
                    allow_redirects=True, 
                    headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"},
                       )
        log(f"Response status code: {response.status_code}", "info")
        log(f"Response headers: {response.headers}", "info")
        response.raise_for_status()

        log(f"The JSON response: {response.json()} | The found URL: {response.url}", "info")

        return response.url
    except Exception as e:
        log(f"Failed to fetch SteelSeries GG installer URL: {e}", "error")
        return None
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


def download_file(
        url: str | None = None,
        filename: str = "SteelSeries_GG_installer.exe", 
        path_to_save: Path | None | str = None
) -> bool:
    """Downloads the SteelSeries GG installer to the specified path"""
    url = take_file_url()
    data = url.json()
    for exe in data.get("assets", []):
        if exe["name"].endswith(".exe"):
            url = exe["browser_download_url"]
            break

    if url is None:
        log("Failed to get SteelSeries GG installer URL.", "error")
        assert url is not None, "Failed to get SteelSeries GG installer URL."
    else:
        log(f"Downloading SteelSeries GG installer from: {url}", "info")    
        return True

    response = get(url, stream=True)        
    default_path_to_save: None | str | Path = Path.home() / "AutoWindowsSetup" / filename
    if path_to_save is None:
        path_to_save = Path(default_path_to_save)

    # -------------------------------------------
    log("Before with open() |\nDownloading SteelSeries GG installer...", "info")
    with open(path_to_save, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
            log(f"Downloading... {len(chunk)} bytes written.", "info")
    log(f"✅ Downloaded SteelSeries GG installer to: {path_to_save}")
    return True

if main := __name__ == "__main__":
    download_file()