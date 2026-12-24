"""story-wide rules, applied by scripts/mcshort to every shot (S.shot calls on_shot; S.write calls post)."""


def on_shot(sid, d):
    """d = the shot's direction dict, before it is stored. e.g. d.setdefault("atmo", {"density": 0.01})"""


def post(S):
    """S = the whole Short before writing, e.g. a block changed in one shot stays changed in every later shot."""
