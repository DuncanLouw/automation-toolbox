; Everyday shortcuts and per-app key remaps (AutoHotkey v1.1)
; See README.md for what each one does.

; ---------- Everywhere ----------
^+Delete::ExitApp                  ; Ctrl+Shift+Delete closes this script
!Numpad3::SendInput {U+00EA} ;ê
!Numpad2::SendInput {U+00A7} ;§
^up::Send, {Home}
^down::Send, {End}
+bs::Send {Delete}
^+bs::Send ^{Delete}
^#c::^#F24

; ---------- Per app ----------
#IfWinActive, ahk_exe paintdotnet.exe
    XButton1::MButton
    ^+z::Send ^y
#IfWinActive, ahk_class CabinetWClass ; File Explorer
    ^+z::Send ^y
#IfWinActive, ahk_exe WINWORD.EXE
    ^+z::Send ^y
    !up::+!up
    !down::+!down
#IfWinActive, ahk_exe ONENOTE.EXE
    +WheelUp::WheelLeft
    +WheelDown::WheelRight
    !up::+!up
    !down::+!down
    ^+z::Send ^y
    NumpadDot::,
#IfWinActive, ahk_exe Godot_v4.0.3-stable_win64.exe
    XButton1::MButton
#IfWinActive, Dungeon Alchemist
    XButton1::MButton
#IfWinActive, ahk_exe inkscape.exe
    XButton1::MButton
#IfWinActive, CapCut
    w::^k
    e::w
    ^e::Send e
    ^+e::Send E
    WheelUp::
        Send {WheelLeft}
        Send {WheelUp}
    return
    WheelDown::
        Send {WheelRight}
        Send {WheelDown}
    return
    ^v::
        Clipboard := Clipboard
        Send, ^v
    return
#IfWinActive
