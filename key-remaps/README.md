# key-remaps

The AutoHotkey script I keep running all day: a few shortcuts that work everywhere, plus remaps for specific apps so they all behave the same way.

## Everywhere

| Shortcut | What it does |
|---|---|
| Ctrl+Up / Ctrl+Down | Home / End, to jump to the start or end of a line when moving around code |
| Shift+Backspace | Delete (deletes forwards) |
| Ctrl+Shift+Backspace | Ctrl+Delete (deletes the next word) |
| Alt+Numpad3 | Types ê |
| Alt+Numpad2 | Types § |
| Ctrl+Win+C | Sends Ctrl+Win+F24 instead, so Windows' colour filter shortcut doesn't trigger |
| Ctrl+Shift+Delete | Closes the script |

## Per app

| App | Remaps |
|---|---|
| Word, OneNote, File Explorer, paint.net | Ctrl+Shift+Z redoes (sends Ctrl+Y), like in most other programs |
| Word, OneNote | Alt+Up / Alt+Down move the current paragraph up or down |
| OneNote | Shift+scroll scrolls sideways; the numpad's `.` key types a comma |
| Inkscape, Godot, Dungeon Alchemist, paint.net | The mouse's back button acts as a middle click, for panning the canvas |
| CapCut | W sends Ctrl+K and E sends W (Ctrl+E types a normal e); the scroll wheel also scrolls the timeline sideways; Ctrl+V pastes as plain text |

## Needs

[AutoHotkey v1.1](https://www.autohotkey.com/) on Windows. Double-click `key_remaps.ahk` to start it. Press Ctrl+Shift+Delete, or right-click the green **H** in the system tray, to exit.
