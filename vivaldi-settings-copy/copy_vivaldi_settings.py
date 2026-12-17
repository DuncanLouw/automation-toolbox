# Copy Vivaldi UI settings (keyboard shortcuts, gestures, themes, toolbars, etc.)
# from one profile to another WITHOUT copying the profile's identity, sync/account
# state, or pointers to data that only exists in the source profile.

# Usage (close Vivaldi completely first):
#     python copy_vivaldi_settings.py
#     python copy_vivaldi_settings.py "Default" "Profile 1"         (explicit)
#     python copy_vivaldi_settings.py SRC_FILE DST_FILE --out OUT   (test on copies)

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

# Settings to copy, as dotted paths into the Preferences JSON.
# Each one REPLACES the same entry in the target profile. Comment out anything
# you don't want carried over.
KEYS = [
    "vivaldi.actions",                    # keyboard shortcuts + mouse gestures
    "vivaldi.keyboard",                   # single-key shortcuts toggle, Tab focus behaviour
    "vivaldi.chained_commands",           # command chains
    "vivaldi.address_bar",                # address bar options
    "vivaldi.tabs",                       # tab bar / stacking / closing behaviour
    "vivaldi.theme",                      # light/dark theme schedule
    "vivaldi.themes",                     # theme definitions
    "vivaldi.toolbars",                   # toolbar button layout
    "vivaldi.layouts",                    # saved layouts
    "vivaldi.panels",                     # panel setup, incl. web panels
    "vivaldi.panel_editor",               # panel bar contents
    "vivaldi.status_bar",
    "vivaldi.auto_hide",
    "vivaldi.downloads",
    "vivaldi.webpages",
    "vivaldi.system.show_exit_confirmation_dialog",
    "settings.a11y",                      # caret browsing etc.
    "webkit.webprefs",
    "intl.selected_languages",
    "spellcheck.dictionaries",
    # "savefile.default_directory",       # default download/save folder
]

# Deliberately NOT copied (these are what break a whole-file copy):
#   vivaldi_account, sync, gaia_cookie, google.services, enterprise_profile_guid,
#   profile.*  (name, avatar, password hashes, site permissions), sessions,
#   vivaldi.workspaces, vivaldi.mail, vivaldi.features, vivaldi.list,
#   vivaldi.startpage, vivaldi.dashboard, default_search_provider_data,
#   account_values, extensions, browser.window_placement

MISSING = object()


def get_path(d, path):
    for k in path.split("."):
        if not isinstance(d, dict) or k not in d:
            return MISSING
        d = d[k]
    return d


def set_path(d, path, value):
    keys = path.split(".")
    for k in keys[:-1]:
        if not isinstance(d.get(k), dict):
            d[k] = {}
        d = d[k]
    d[keys[-1]] = value


def vivaldi_running():
    if os.name != "nt":
        return False
    out = subprocess.run(
        ["tasklist", "/FI", "IMAGENAME eq vivaldi.exe"],
        capture_output=True, text=True,
    ).stdout.lower()
    return "vivaldi.exe" in out


def main():
    args = [a for a in sys.argv[1:] if a != "--out"]
    out_path = None
    if "--out" in sys.argv:
        out_path = Path(sys.argv[sys.argv.index("--out") + 1])
        args.remove(str(out_path))

    if len(args) == 2 and (Path(args[0]).is_file() or Path(args[1]).is_file()):
        src, dst = Path(args[0]), Path(args[1])
    else:
        user_data = Path(os.environ.get("LOCALAPPDATA", "")) / "Vivaldi" / "User Data"
        src_name, dst_name = (args + ["Default", "Profile 1"][len(args):])[:2]
        src = user_data / src_name / "Preferences"
        dst = user_data / dst_name / "Preferences"

    if out_path is None and vivaldi_running():
        sys.exit("Vivaldi is still running. Close every window (and check the "
                 "system tray / Task Manager for vivaldi.exe), then run this again.")

    for p in (src, dst):
        if not p.is_file():
            sys.exit(f"Not found: {p}")

    with open(src, encoding="utf-8") as f:
        src_prefs = json.load(f)
    with open(dst, encoding="utf-8") as f:
        dst_prefs = json.load(f)

    print(f"From: {src}  ({get_path(src_prefs, 'profile.name')})")
    print(f"To:   {dst}  ({get_path(dst_prefs, 'profile.name')})\n")

    for key in KEYS:
        value = get_path(src_prefs, key)
        if value is MISSING:
            print(f"  skip   {key}  (not set in source)")
            continue
        set_path(dst_prefs, key, value)
        print(f"  copied {key}")

    target = out_path or dst
    if out_path is None:
        backup = dst.with_name(f"Preferences.backup-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(dst, backup)
        print(f"\nBackup of the original: {backup}")

    tmp = target.with_name(target.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dst_prefs, f, ensure_ascii=False, separators=(",", ":"))
    with open(tmp, encoding="utf-8") as f:
        json.load(f)  # sanity check: must parse back cleanly
    os.replace(tmp, target)
    print(f"Wrote: {target}")


if __name__ == "__main__":
    main()