"""FR : Refuser une capture quand la fenêtre du processus testé est inutilisable.
EN: Reject capture when the test process window is unusable.
"""

import ctypes
import subprocess

if __package__:
    from .capture_validation import MIN_SIZE, CaptureError
else:
    from capture_validation import MIN_SIZE, CaptureError


def window_state(pid):
    """FR : Lire les fenêtres du processus testé sans les déplacer ni les activer.
    EN: Read test-process windows without moving or activating them.
    """
    if not hasattr(ctypes, 'windll'):
        return {'unavailable': 'Windows only / Windows seulement'}
    from ctypes import wintypes
    user = ctypes.windll.user32
    windows = []
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    user.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.DWORD))
    user.GetClientRect.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.RECT))
    user.IsWindowVisible.argtypes = (wintypes.HWND,)
    user.IsIconic.argtypes = (wintypes.HWND,)

    @callback_type
    def visit(handle, _):
        owner = wintypes.DWORD()
        user.GetWindowThreadProcessId(handle, ctypes.byref(owner))
        if owner.value == pid:
            rect = wintypes.RECT()
            user.GetClientRect(handle, ctypes.byref(rect))
            windows.append({'handle': handle, 'visible': bool(user.IsWindowVisible(handle)),
                            'minimized': bool(user.IsIconic(handle)),
                            'width': rect.right - rect.left, 'height': rect.bottom - rect.top})
        return True

    if not user.EnumWindows(visit, 0):
        raise OSError('Lecture des fenêtres impossible / Cannot read windows')
    return windows


class CaptureWindowError(CaptureError):
    """FR : Conserver l’état refusé pour le rapport du lanceur.
    EN: Preserve rejected state for the launcher report.
    """

    def __init__(self, reason, report):
        self.report = {**report, 'status': 'rejected', 'reason': reason}
        super().__init__(reason + ' — Nouvel essai : garder une seule fenêtre '
                         'visible et non réduite. / '
                         'New test: keep one visible, non-minimized window.')


def check_capture_window(pid):
    """FR : Ne jamais restaurer, activer ou fermer une fenêtre dans ce contrôle.
    EN: Never restore, activate or close a window in this check.
    """
    if isinstance(pid, bool) or not isinstance(pid, int) or pid <= 0:
        raise ValueError('PID invalide / Invalid PID')
    try:
        windows = window_state(pid)
    except OSError as error:
        raise CaptureWindowError(str(error), {'pid': pid, 'windows': []}) from error
    report = {'pid': pid, 'windows': windows}
    if not isinstance(windows, list):
        # FR : Le garde-fou des images reste actif sur les autres plateformes.
        # EN: Image validation remains active on other platforms.
        return {**report, 'status': 'unsupported'}
    visible = [w for w in windows if w['visible']]
    if len(visible) != 1:
        raise CaptureWindowError('Fenêtre absente ou ambiguë / Missing or ambiguous window', report)
    window = visible[0]
    if window['minimized']:
        raise CaptureWindowError('Fenêtre réduite / Minimized window', report)
    if window['width'] < MIN_SIZE[0] or window['height'] < MIN_SIZE[1]:
        raise CaptureWindowError('Fenêtre trop petite / Window too small', report)
    return {**report, 'status': 'ready'}


def capture_startupinfo():
    """FR : Demander une fenêtre normale sans l’activer, au lancement seulement.
    EN: Request a normal window without activation, only at launch.
    """
    if not hasattr(subprocess, 'STARTUPINFO'):
        return None
    startup = subprocess.STARTUPINFO()
    startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow = 4  # SW_SHOWNOACTIVATE
    return startup


