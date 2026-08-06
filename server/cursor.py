import ctypes
from ctypes import wintypes
import time
import state

user32 = ctypes.windll.user32

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    user32.SetProcessDPIAware()

SCREEN_W = user32.GetSystemMetrics(0)
SCREEN_H = user32.GetSystemMetrics(1)

MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004

VK_SHIFT = 0x10
VK_P = 0x50

TICK_RATE = 120

canvas_rect = None
pen_down = False

pen_control_enabled = True
_hotkey_was_down = False


def set_canvas_to_foreground_window():
    global canvas_rect

    hwnd = user32.GetForegroundWindow()
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))

    canvas_rect = (rect.left, rect.top, rect.right, rect.bottom)

    print(f"Canvas set: {canvas_rect}")


def set_canvas_rect(left, top, right, bottom):
    global canvas_rect

    canvas_rect = (left, top, right, bottom)

    print(f"Canvas set: {canvas_rect}")


def clear_canvas():
    global canvas_rect

    canvas_rect = None

    print("Canvas cleared - full screen")


def _map_to_canvas(nx, ny):
    if canvas_rect:
        left, top, right, bottom = canvas_rect
        x = left + int(nx * (right - left))
        y = top + int(ny * (bottom - top))
    else:
        x = int(nx * SCREEN_W)
        y = int(ny * SCREEN_H)

    return x, y


def _check_toggle_hotkey():
    global pen_control_enabled, _hotkey_was_down, pen_down

    shift_down = bool(user32.GetAsyncKeyState(VK_SHIFT) & 0x8000)
    p_down = bool(user32.GetAsyncKeyState(VK_P) & 0x8000)
    combo_down = shift_down and p_down

    if combo_down and not _hotkey_was_down:
        pen_control_enabled = not pen_control_enabled
        print(f"Pen control {'ENABLED' if pen_control_enabled else 'DISABLED - mouse is free'}")

        if not pen_control_enabled and pen_down:
            user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
            pen_down = False

    _hotkey_was_down = combo_down


def update():
    global pen_down

    if not pen_control_enabled:
        return

    packet = state.latest_packet

    x, y = _map_to_canvas(packet["x"], packet["y"])
    user32.SetCursorPos(x, y)

    buttons = int(packet["buttons"])
    tip_down = bool(buttons & 1)

    if tip_down and not pen_down:
        user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        pen_down = True

    elif not tip_down and pen_down:
        user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        pen_down = False


def run():
    try:
        while True:
            _check_toggle_hotkey()
            update()
            time.sleep(1 / TICK_RATE)
    finally:
        clear_canvas()