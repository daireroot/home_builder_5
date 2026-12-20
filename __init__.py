"""Home Builder 5 - Castellano.

Complemento independiente que traduce al castellano la interfaz del add-on
Home Builder 5 (de Andrew Peel / CreativeDesigner3D). No modifica el original:
registra un diccionario de traducción en Blender y, además, traduce los textos
que Home Builder dibuja a mano en la vista 3D (pestañas, modos de selección,
indicaciones), que Blender no traduce por sí solo.

Uso: instala Home Builder 5 y este complemento, pon el idioma de Blender en
Español y activa Preferencias > Interfaz > Traducción > Interfaz.
"""
import bpy
import blf

from .translations_es import ES
from .hud_es import HUD

_DOMAIN = __package__ or __name__

# Diccionario completo: los textos de la interfaz tienen prioridad.
_ALL = {**HUD, **ES}

_orig = {}


def _build():
    # Los operadores usan el contexto "Operator"; el resto, "*".
    table = {}
    for msg, tr in _ALL.items():
        table[("*", msg)] = tr
        table[("Operator", msg)] = tr
    return {"es": table, "es_ES": table}


def _active():
    try:
        if not bpy.context.preferences.view.use_translate_interface:
            return False
        return bpy.app.translations.locale.startswith("es")
    except Exception:
        return False


# Versión en MAYÚSCULAS del diccionario (Home Builder dibuja algunas pestañas
# y cabeceras en mayúsculas: ROOMS, LIBRARY, OPTIONS, WALLS...).
_UP = {}
for _k, _v in _ALL.items():
    _UP.setdefault(_k.upper(), _v.upper())


def _lookup(text):
    t = _ALL.get(text)
    if t:
        return t
    if text.endswith(":") and len(text) > 2:
        t = _ALL.get(text[:-1])
        if t:
            return t + ":"
    if text.isupper():
        t = _UP.get(text)
        if t:
            return t
    return None


def _tr(text):
    if not isinstance(text, str) or not text or not _active():
        return text
    t = _lookup(text)
    if t:
        return t
    if " | " in text:
        return " | ".join(_lookup(p) or p for p in text.split(" | "))
    return text


def _draw(font_id, text, *args, **kwargs):
    return _orig["draw"](font_id, _tr(text), *args, **kwargs)


def _dimensions(font_id, text, *args, **kwargs):
    return _orig["dimensions"](font_id, _tr(text), *args, **kwargs)


def _patch_blf():
    if "draw" in _orig:
        return
    _orig["draw"] = blf.draw
    _orig["dimensions"] = blf.dimensions
    blf.draw = _draw
    blf.dimensions = _dimensions


def _unpatch_blf():
    if "draw" in _orig:
        blf.draw = _orig.pop("draw")
        blf.dimensions = _orig.pop("dimensions")


def register():
    try:
        bpy.app.translations.register(_DOMAIN, _build())
    except ValueError:
        bpy.app.translations.unregister(_DOMAIN)
        bpy.app.translations.register(_DOMAIN, _build())
    _patch_blf()


def unregister():
    _unpatch_blf()
    try:
        bpy.app.translations.unregister(_DOMAIN)
    except (ValueError, KeyError):
        pass
