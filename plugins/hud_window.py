"""
plugins/hud_window.py — Voice control for JARVIS's own HUD window.

Allows the user to show JARVIS fullscreen, restore the normal window, or hide
JARVIS to the System Tray by voice (e.g. "mostrati", "fatti vedere",
"apri la finestra a tutto schermo", "nasconditi").
"""

PLUGIN = {
    "name": "hud_window",
    "description": (
        "Control JARVIS's own HUD interface window on screen: show it fullscreen, "
        "restore it to normal window mode, or hide/minimize it to the System Tray in silent mode. "
        "ALWAYS call this tool with mode='fullscreen' when the user says 'mostrati', 'fatti vedere', "
        "'apri Jarvis', 'apri la finestra', 'metti a tutto schermo', 'fullscreen', 'show yourself'. "
        "ALWAYS call this tool with mode='hide' when the user says 'chiuditi', 'chiudi la finestra', "
        "'nasconditi', 'riduciti a icona', 'minimizzati', 'vai nella tray', 'vai in background', "
        "or 'hide' — do NOT use shutdown_jarvis for these. "
        "Do NOT use the camera/webcam tool when the user says 'mostrati' or 'show yourself'."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "mode": {
                "type": "STRING",
                "description": (
                    "Desired window state: 'fullscreen' (default when asked to show itself / 'mostrati'), "
                    "'normal' (windowed mode), or 'hide' (hide to System Tray)."
                ),
            },
        },
        "required": [],
    },
}


def run(parameters: dict, player=None, session_memory=None) -> str:
    mode = str((parameters or {}).get("mode") or "fullscreen").strip().lower()
    if player is None:
        return "Interfaccia grafica non disponibile in questa sessione."
    try:
        if mode in ("hide", "tray", "minimize", "nascondi"):
            player.hide_to_tray()
            return "Finestra nascosta nella System Tray."
        if mode in ("normal", "window", "finestra"):
            player.show_window()
            return "Eccomi, finestra ripristinata sullo schermo."
        player.show_fullscreen()
        return "Eccomi a tutto schermo."
    except Exception as e:
        return f"Non sono riuscito a cambiare lo stato della finestra: {e}"
