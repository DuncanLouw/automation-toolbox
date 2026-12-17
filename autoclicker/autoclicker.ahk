; Simple auto-clicker (AutoHotkey v1.1)
; F8 turns clicking on/off, F9 is an emergency stop.

Toggle := 0

F8::
    Toggle := !Toggle
    ToolTip % "" (Toggle ? "ON" : "OFF")
    SetTimer, RemoveToolTip, -2000
    if (Toggle) {
        SetTimer, AutoClick, 10   ; speed in ms
    } else {
        SetTimer, AutoClick, Off
    }
return

F9::  ; emergency stop
    Toggle := 0
    SetTimer, AutoClick, Off
return

RemoveToolTip:
    ToolTip
return

AutoClick:
    Click
return
