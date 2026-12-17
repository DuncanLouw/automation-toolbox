# vivaldi-settings-copy

Copies Vivaldi's interface settings from one profile to another: keyboard shortcuts, mouse gestures, themes, toolbars, panels, tab behaviour and more.

Copying a whole profile's settings file breaks things, because it also carries the profile's identity, sync and account state, and pointers to data that only exists in the old profile. This script copies only the settings you'd actually want, so a new profile can look and work like your main one.

## Needs

Python 3.10+ on Windows (it finds profiles in `%LOCALAPPDATA%\Vivaldi\User Data`). No extra packages.

## Usage

Close Vivaldi completely first, including from the system tray. The script won't run while `vivaldi.exe` is open.

```
python copy_vivaldi_settings.py                        # Default -> Profile 1
python copy_vivaldi_settings.py "Default" "Profile 2"  # choose the profiles
```

Profile folders are named `Default`, `Profile 1`, `Profile 2` and so on. Open `vivaldi://about` in a profile to see its folder.

To try it on copies first, pass two `Preferences` files and an output path:

```
python copy_vivaldi_settings.py copies/source/Preferences copies/target/Preferences --out copies/result/Preferences
```

## How it works

Vivaldi keeps each profile's settings in a JSON file called `Preferences`. The script copies a list of keys (`KEYS`, at the top of the script) from the source file into the target file. Comment out any key you don't want copied.

Before changing anything, it saves a backup of the target file next to it (`Preferences.backup-YYYYMMDD-HHMMSS`). It then writes to a temporary file, checks that it reads back as valid JSON, and only then replaces the original.
