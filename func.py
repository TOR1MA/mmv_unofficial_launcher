import requests
import zipfile
import subprocess
from config import ME3, MINGIT, WITCHYBND, GIT_LFS, MINGIT_EXE
from pathlib import Path
from shutil import rmtree, move

KNOWN_TARGETS = {
    "mingit": ("MinGit-", "-64-bit.zip"),
    "WitchyBND": ("WitchyBND-", "-win-x64.zip"),
    "git_lfs": ("git-lfs-windows-amd64-", ".zip")
}

NETWORK_ERRORS = (requests.exceptions.ConnectionError, requests.exceptions.Timeout)


class NoInternetNoLocalInstall(Exception):
    """No internet connection and no local component"""


def get_data(api_url: str) -> dict:
    r = requests.get(api_url, timeout=10)
    r.raise_for_status()
    data = r.json()
    return data


def try_get_data(api_url: str) -> dict | None:
    try:
        return get_data(api_url)
    except NETWORK_ERRORS:
        return None


def get_latest_version(data: dict, target="", startswith="", endswith="") -> tuple:
    if target not in KNOWN_TARGETS:
        raise ValueError(f"Unkown target: ({target})")
    startswith, endswith = KNOWN_TARGETS[target]
    for asset in data["assets"]:
        name = asset["name"]
        if name.startswith(startswith) and name.endswith(endswith):
            return name, asset["browser_download_url"]
    raise ValueError(f"Asset '{target}' is not found in release")


def download(url: str, download_as: str) -> None:
    subprocess.run(["curl", "-L", "-o", f"{download_as}.zip",
                    url], check=True)


def unzip(file: str, dest: str | None) -> None:
    if dest is not None:
        Path(dest).mkdir(exist_ok=True)
    with zipfile.ZipFile(file) as zf:
        zf.extractall(dest)
    Path(file).unlink()


def download_latest_version(target: str, data: dict) -> str:
    match target:
        case "mingit":
            version, download_url = get_latest_version(data=data, target=target)
            download(url=download_url, download_as=MINGIT)
            unzip(dest=MINGIT, file=f"{MINGIT}.zip")
        case "me3":
            subprocess.run(["curl", "-L", "-o", f"{ME3}.zip",
                            "https://github.com/garyttierney/me3/releases/latest/download/me3-windows-amd64.zip"],
                           check=True)
            unzip(dest=ME3, file=f"{ME3}.zip")
            version = data["tag_name"]
        case "WitchyBND":
            version, download_url = get_latest_version(data=data, target=target)
            download(url=download_url, download_as=WITCHYBND)
            unzip(dest=WITCHYBND, file=f"{WITCHYBND}.zip")
        case "git_lfs":
            version, download_url = get_latest_version(data=data, target=target)
            download(url=download_url, download_as=GIT_LFS)
            unzip(dest="temp", file=f"{GIT_LFS}.zip")
            folder = next(Path("temp").iterdir())
            Path(MINGIT_EXE).parent.mkdir(exist_ok=True)
            for item in folder.iterdir():
                move(item, Path(MINGIT_EXE).parent / item.name)
            rmtree("temp")
        case _: raise ValueError(f"Unkown target: ({target})")
    return version


def ensure_components(target: str, api_url: str, exe_path: Path, config: dict, version_key: str) -> None:
    data = try_get_data(api_url)

    if data is None:
        if exe_path.exists():
            print(f"No internet connection - using local {target}")
            return
        raise NoInternetNoLocalInstall(f"No internet connection and {target} is not installed")

    latest_version = data["tag_name"] if target == "me3" else get_latest_version(data, target=target)[0]

    if not exe_path.exists() or config.get(version_key) != latest_version:
        config[version_key] = download_latest_version(target=target, data=data)
