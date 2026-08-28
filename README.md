## Unofficial MMV Launcher
### A Windows-only launcher for updating and launching MMV.
## Features:
- Fully automated MMV installation
- Automatic installation and updates of portable versions of:
  - MinGit
  - Git LFS
  - ME3
- DLL mods support
- Skins replacement support
## Requirements:
- [Python 3.12](https://www.python.org/downloads/)
- [Requests](https://pypi.org/project/requests/)
> MinGit, Git LFS, and ME3 are automatically downloaded and updated by the launcher.
## Installation:
Download latest pre-built version from [Releases page](https://github.com/TOR1MA/mmv_unofficial_launcher/releases/latest).
## Building:
1. Clone the repository
```
git clone https://github.com/TOR1MA/mmv_unofficial_launcher
cd mmv_unofficial_launcher
```
2. Install Requests
```
pip install requests
```
3. Run the application
```
python src/main.py
```
## Usage:
### DLL files:
Place your DLL files and any files required by them in the **dll** folder  
  
Example:
```
mmv_unofficial_launcher/
└──src
    ├──MMV_Unofficial_Launcher.exe
    └──dll/
        ├──VisionOfNightreign.dll  
        └──VisionOfNightreign.ini  
```
### Skins Replacement:
Create **parts** folder inside **additional_mods/active** and place your skin files here.  
  
Example:
```
mmv_unofficial_launcher/
└──src
    ├──MMV_Unofficial_Launcher.exe
    └──additional_mods/
        └──active/
            └──parts/
                ├──bd_m_5090.partsbnd.dcx  
                ├──lg_m_5090.partsbnd.dcx  
                ├──am_m_5090.partsbnd.dcx  
                └──hd_m_5090.partsbnd.dcx  
```
