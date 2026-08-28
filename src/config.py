from pathlib import Path
import json

DEFAULT_CONFIG = {
    "mingit_version": "",
    "me3_version": "",
    "git_lfs": ""
}

MINGIT = "mingit"
ME3 = "me3"
WITCHYBND = "WitchyBND"
GIT_LFS = "git_lfs"
MINGIT_API_URL = "https://api.github.com/repos/git-for-windows/git/releases/latest"
ME3_API_URL = "https://api.github.com/repos/garyttierney/me3/releases/latest"
WITCHYBND_API_URL = "https://api.github.com/repos/ividyon/WitchyBND/releases/latest"
GIT_LFS_API_URL = "https://api.github.com/repos/git-lfs/git-lfs/releases/latest"
MINGIT_EXE = Path(MINGIT) / "cmd" / "git.exe"
ME3_EXE = Path(ME3) / "bin" / "me3.exe"
GIT_LFS_EXE = Path(MINGIT) / "cmd" / "git-lfs.exe"


def save(config_path: str, config: dict) -> None:
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)


def load(config_path: str) -> dict:
    if not Path(config_path).exists():
        save(config_path, DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()
    with open(config_path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return DEFAULT_CONFIG.copy()
