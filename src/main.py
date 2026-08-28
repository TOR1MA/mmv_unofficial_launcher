import subprocess
import config
import func
from pathlib import Path
from os import path, mkdir, environ, pathsep
from config import MINGIT_EXE, ME3_EXE, ME3_API_URL, MINGIT_API_URL, GIT_LFS_API_URL, GIT_LFS_EXE

config_dump = config.load("config.json")

if not path.exists("dll"):
    mkdir("dll")
Path("additional_mods/active").mkdir(parents=True, exist_ok=True)
Path("additional_mods/inactive").mkdir(parents=True, exist_ok=True)

try:
    func.ensure_components("mingit", MINGIT_API_URL, MINGIT_EXE, config_dump, "mingit_version")
    func.ensure_components("me3", ME3_API_URL, ME3_EXE, config_dump, "me3_version")
    func.ensure_components("git_lfs", GIT_LFS_API_URL, GIT_LFS_EXE, config_dump, "git_lfs")
except func.NoInternetNoLocalInstall as e:
    print(f"Error {e}")
    raise SystemExit(1)

config.save("config.json", config_dump)

env = environ.copy()
env["PATH"] = str(MINGIT_EXE.parent.resolve()) + pathsep + env["PATH"]

if not path.exists("MMV-Launcher"):
    subprocess.run([MINGIT_EXE, "clone", "--depth", "1", "--filter=blob:none", "https://github.com/Daybreak-Team/MMV-Launcher"], check=True, env=env)
if not path.exists("mmv_me3_file"):
    subprocess.run([MINGIT_EXE, "clone", "https://github.com/TOR1MA/mmv_me3_file"], check=True, env=env)
try:
    subprocess.run([MINGIT_EXE, "-C", "MMV-Launcher", "pull"], check=True, env=env)
    subprocess.run([MINGIT_EXE, "-C", "MMV-Launcher", "lfs", "pull"], check=True, env=env)
    subprocess.run([MINGIT_EXE, "-C", "mmv_me3_file", "pull"], check=True, env=env)
except subprocess.CalledProcessError as e:
    print(f"Error: {e} - Using local version of mod")

me3_launch_params = [ME3_EXE, "launch", "-p", Path("mmv_me3_file") / "MMV.me3"]

dll_files = [f for f in Path("dll").iterdir() if f.suffix == ".dll"]
for file in dll_files:
    me3_launch_params.extend(["-n", file])

subprocess.run(me3_launch_params)
