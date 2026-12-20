# Home Builder 5 - Castellano

Complemento independiente de Blender que traduce al castellano la interfaz de
[Home Builder 5](https://github.com/CreativeDesigner3D/home_builder_5) (de Andrew Peel),
sin modificarlo.

## Instalación
1. Instala el Home Builder 5 original.
2. Descarga este repositorio como ZIP (Code > Download ZIP) e instálalo en
   Preferencias > Add-ons > Instalar desde disco.
3. En Preferencias > Interfaz > Traducción: idioma Español (España) y activa **Interfaz**.

Requiere Blender 5.0 o superior. Si actualizas desde una versión anterior del
complemento, instálalo encima y reinicia Blender.

## Qué traduce
- Etiquetas, descripciones y opciones de la interfaz (unos 8.700 textos).
- Los textos que Home Builder dibuja a mano en la vista 3D: pestañas, modos de
  selección, paletas e indicaciones.

## Qué no traduce
- Los avisos que el add-on lanza por código (`self.report`).
- Los textos con partes variables (nombres, números).
- Las cifras en pulgadas escritas dentro de las descripciones (por ejemplo «3/4"»).

## Archivos
- `translations_es.py`: diccionario inglés a castellano de la interfaz.
- `hud_es.py`: textos dibujados a mano en la vista 3D.
- `__init__.py`: registra las traducciones en Blender.

## Créditos y licencia
Home Builder 5 es obra de Andrew Peel (CreativeDesigner3D), bajo GPL-3.0.
Este complemento mantiene esa licencia (ver `LICENSE`).
