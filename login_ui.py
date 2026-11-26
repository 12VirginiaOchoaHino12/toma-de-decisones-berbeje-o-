"""Pantalla de acceso (login) - SOLO presentacion. No contiene logica de autenticacion ni acceso a datos.

Es autonomo: no depende de ui.py ni de estilos.css. El HTML que se envia a st.markdown va siempre en UNA sola
linea (sin sangria ni lineas en blanco); si no, Streamlit lo interpreta como bloque de codigo.
"""
import base64
import html
from datetime import datetime
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
MARCA = "Bus Leito"                          # <- nombre de marca que se muestra
SUBMARCA = "Sistema de Decisiones y Flota"
UNIDAD = "Unidad 26"
ANDEN = "Andén 40"
SALIDA = "17:00"                             # hora de salida/citacion que se muestra en la franja de ruta
RUTA = ("Oruro", "Tarija", "Bermejo")
VERSION = "v2.4"
# La foto se busca en datos/ (bus.jpg, bus.jpeg, bus.png o bus.webp). Sin foto, la franja sale en verde.
NOMBRES_FOTO = ("bus.jpg", "bus.jpeg", "bus.png", "bus.webp")
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


def _md(contenido):
    import streamlit as st   # se resuelve en cada llamada
    st.markdown(contenido, unsafe_allow_html=True)


def _esc(valor):
    return html.escape(str(valor), quote=True).replace("$", "&#36;")


def _ico(nombre, extra=""):
    return f'<span class="material-symbols-outlined {extra}" aria-hidden="true">{nombre}</span>'


@lru_cache(maxsize=1)
def _foto_css():
    tipos = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp"}
    for carpeta in (RAIZ / "datos", RAIZ):
        for nombre in NOMBRES_FOTO:
            ruta = carpeta / nombre
            if ruta.exists():
                datos = base64.b64encode(ruta.read_bytes()).decode()
                return f"background-image:url('data:image/{tipos[ruta.suffix]};base64,{datos}');"
    return ""


def ahora_texto(ahora=None):
    a = ahora or datetime.now()
    return f"{a.day:02d} {MESES[a.month - 1]} {a.year} · {a:%H:%M}"


_PERSONA = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23005F3E'%3E"
            "%3Cpath d='M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z'/%3E%3C/svg%3E\")")
_CANDADO = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23005F3E'%3E"
            "%3Cpath d='M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z'/%3E%3C/svg%3E\")")

_CSS = """
@import url("https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Red+Hat+Mono:wght@500;600&family=Red+Hat+Text:wght@600;700&display=swap");
@import url("https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=block");

/* ---------- fondo, circulos y estructura ---------- */
.stApp { background: linear-gradient(135deg, #005F3E 0%, #0D7A52 50%, #006687 100%) !important; overflow-x: hidden; }
.stApp, .stApp button, .stApp input, .stMarkdown, .stMarkdown p, [data-testid="stWidgetLabel"] p { font-family: "Instrument Sans", sans-serif; }
.stApp::before { content: ""; position: fixed; right: -96px; top: -96px; width: 384px; height: 384px; border-radius: 50%; background: #FFFFFF; opacity: .06; pointer-events: none; animation: lg-flota 14s ease-in-out infinite alternate; }
.stApp::after { content: ""; position: fixed; left: -128px; bottom: 0; width: 520px; height: 520px; border-radius: 50%; background: #D98A16; opacity: .06; pointer-events: none; animation: lg-flota 18s ease-in-out infinite alternate-reverse; }
section[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 460px !important; margin: 0 auto; padding: 112px 0 112px !important; position: relative; z-index: 1; }
[data-testid="stElementContainer"]:has(style), [data-testid="stElementContainer"]:has(.lg-top), [data-testid="stElementContainer"]:has(.lg-pie) { position: absolute; width: 0; height: 0; margin: 0; padding: 0; overflow: visible; }
.material-symbols-outlined { font-family: "Material Symbols Outlined"; font-weight: normal; font-style: normal; display: inline-block; width: 1em; height: 1em; line-height: 1; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
.material-symbols-outlined.fill { font-variation-settings: 'FILL' 1; }
@keyframes lg-flota { from { transform: translate(0, 0) scale(1); } to { transform: translate(-18px, 14px) scale(1.04); } }
@keyframes lg-subir { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes lg-pulso { 0% { box-shadow: 0 0 0 0 rgba(166,255,207,.7); } 100% { box-shadow: 0 0 0 8px rgba(166,255,207,0); } }

/* ---------- barra superior y pie de pantalla ---------- */
.lg-top, .lg-pie { position: fixed; left: 0; right: 0; z-index: 5; display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 16px 32px; color: #FFFFFF; }
.lg-top { top: 0; } .lg-pie { bottom: 0; font-size: 12px; font-weight: 600; letter-spacing: .2px; }
.lg-pie .mono { font-family: "Red Hat Mono", monospace; font-weight: 500; }
.lg-marca { display: flex; align-items: center; gap: 8px; }
.lg-marca .logo { width: 40px; height: 40px; border-radius: 12px; background: #005F3E; border: 1px solid rgba(255,255,255,.25); display: flex; align-items: center; justify-content: center; font-size: 22px; color: #FFFFFF; }
.lg-marca .n { font-family: "Red Hat Text", sans-serif; font-weight: 600; font-size: 16px; line-height: 22px; }
.lg-marca .s { font-size: 12px; font-weight: 600; line-height: 16px; color: #A6FFCF; }
.lg-der { display: flex; align-items: center; gap: 8px; }
.lg-term, .lg-estado { display: inline-flex; align-items: center; gap: 6px; padding: 6px 14px; border-radius: 9999px; background: #005F3E; border: 1px solid rgba(255,255,255,.25); font-family: "Red Hat Mono", monospace; font-weight: 500; font-size: 12px; white-space: nowrap; }
.lg-term .material-symbols-outlined { font-size: 16px; color: #D98A16; }
.lg-estado .punto { width: 8px; height: 8px; border-radius: 50%; background: #A6FFCF; animation: lg-pulso 1.8s ease-out infinite; }

/* ---------- tarjeta: foto, franja y ruta ---------- */
.lg-banner { position: relative; height: 144px; border-radius: 24px 24px 0 0; overflow: hidden; background-size: cover; background-position: center; background-color: #0D7A52; box-shadow: 0 25px 50px -12px rgba(0,0,0,.25); animation: lg-subir .5s ease-out both; }
.lg-banner::after { content: ""; position: absolute; inset: 0; background: linear-gradient(to top, #2C322E, rgba(44,50,46,.5), transparent); }
.lg-banner .pie { position: absolute; z-index: 1; left: 24px; right: 24px; bottom: 12px; display: flex; align-items: flex-end; justify-content: space-between; gap: 8px; }
.lg-estrellas { display: flex; gap: 2px; color: #D98A16; font-size: 14px; }
.lg-banner .titulo { font-family: "Red Hat Text", sans-serif; font-weight: 600; font-size: 16px; line-height: 22px; color: #EDF2EC; }
.lg-ambar { display: inline-flex; align-items: center; padding: 2px 10px; border-radius: 9999px; background: #D98A16; color: #161616; font-family: "Red Hat Mono", monospace; font-weight: 500; font-size: 12px; line-height: 16px; white-space: nowrap; }
.lg-banda { display: flex; height: 4px; animation: lg-subir .5s ease-out both; }
.lg-banda > div:nth-child(1) { width: 60%; background: #005F3E; } .lg-banda > div:nth-child(2) { width: 25%; background: #006687; } .lg-banda > div:nth-child(3) { width: 15%; background: #D98A16; }
.lg-ruta { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 24px; background: #FFFFFF; border: 1px solid #BEC9C0; border-top: 0; border-bottom: 1px solid #E5E9E4; font-size: 12px; color: #181D19; animation: lg-subir .55s ease-out both; }
.lg-tramo { display: flex; align-items: center; gap: 6px; flex: 1; min-width: 0; }
.lg-tramo b { font-weight: 600; white-space: nowrap; }
.lg-tramo .p { width: 9px; height: 9px; border-radius: 50%; background: #005F3E; flex-shrink: 0; } .lg-tramo .p.f { background: #D98A16; }
.lg-tramo .l { flex: 1; min-width: 12px; border-top: 2px dashed #A9CDB9; }
.lg-hora { display: inline-flex; align-items: center; gap: 4px; padding: 3px 10px; border-radius: 9999px; background: #E3F4EA; color: #005F3E; font-family: "Red Hat Mono", monospace; font-weight: 500; white-space: nowrap; }
.lg-hora .material-symbols-outlined { font-size: 14px; }

/* ---------- formulario ---------- */
[data-testid="stForm"] { margin-top: -16px; background: #FFFFFF; border: 1px solid #BEC9C0; border-top: 0; border-radius: 0 0 24px 24px; padding: 28px 32px 32px !important; box-shadow: 0 25px 50px -12px rgba(0,0,0,.25); animation: lg-subir .6s ease-out both; }
.lg-tit h2 { margin: 0 !important; padding: 0 !important; font-family: "Red Hat Text", sans-serif !important; font-size: 22px !important; line-height: 28px !important; font-weight: 600 !important; color: #181D19; }
.lg-tit p { margin: 4px 0 0; font-size: 14px; line-height: 20px; color: #3E4942; }
.lg-et { display: flex; align-items: center; justify-content: space-between; font-size: 12px; font-weight: 600; letter-spacing: .2px; color: #181D19; margin-bottom: -8px; }
.lg-et a { color: #006687; text-decoration: none; } .lg-et a:hover { text-decoration: underline; }
[data-testid="stForm"] [data-baseweb="input"], [data-testid="stForm"] [data-baseweb="base-input"] { background: rgba(240,245,239,.6) !important; border-radius: 8px !important; border-color: #BEC9C0 !important; }
[data-testid="stForm"] [data-baseweb="input"]:focus-within { border-color: #005F3E !important; box-shadow: 0 0 0 2px rgba(0,95,62,.2) !important; }
[data-testid="stForm"] input { font-size: 14px; color: #181D19; }
[data-testid="InputInstructions"] { display: none !important; }
.st-key-login_usuario input, .st-key-login_clave input { padding-left: 40px !important; background-repeat: no-repeat !important; background-position: 12px center !important; background-size: 20px 20px !important; }
.st-key-login_usuario input { background-image: __PERSONA__ !important; }
.st-key-login_clave input { background-image: __CANDADO__ !important; }
.lg-fila { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 14px; color: #3E4942; padding-top: 2px; }
.lg-fila .chk { display: inline-flex; align-items: center; gap: 8px; } .lg-fila .chk .material-symbols-outlined { color: #005F3E; font-size: 20px; }
.lg-op { display: inline-flex; align-items: center; gap: 4px; padding: 4px 10px; border-radius: 9999px; background: #F0F5EF; border: 1px solid #BEC9C0; color: #006687; font-size: 12px; font-weight: 600; }
.lg-op .material-symbols-outlined { font-size: 14px; }
[data-testid="stFormSubmitButton"] > button { width: 100%; padding: 12px 20px; border: 0; border-radius: 8px; background: #005F3E; color: #FFFFFF; font-weight: 600; font-size: 14px; letter-spacing: .1px; box-shadow: 0 1px 2px rgba(0,0,0,.12); transition: background .1s ease-out, transform .1s ease-out; }
[data-testid="stFormSubmitButton"] > button:hover { background: #0D7A52; color: #FFFFFF; border: 0; }
[data-testid="stFormSubmitButton"] > button:active { transform: scale(.99); }
[data-testid="stFormSubmitButton"] > button:focus-visible { box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px #005F3E; }
[data-testid="stFormSubmitButton"] > button p { color: #FFFFFF; }
[data-testid="stFormSubmitButton"] > button p::after { content: " al panel  \\2192"; }
[data-testid="stAlert"] { border-radius: 12px; margin-top: 12px; }

/* ---------- extras debajo de la tarjeta ---------- */
.lg-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 20px; animation: lg-subir .7s ease-out both; }
.lg-chip { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 9999px; background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.25); color: #FFFFFF; font-size: 12px; font-weight: 600; letter-spacing: .1px; }
.lg-chip .material-symbols-outlined { font-size: 16px; color: #A6FFCF; }
.lg-seg { display: flex; align-items: center; justify-content: center; gap: 6px; margin-top: 12px; font-size: 12px; color: #D5F5E3; text-align: center; }
.lg-seg .material-symbols-outlined { font-size: 14px; color: #D98A16; }

/* ---------- pantallas pequenas y movimiento reducido ---------- */
@media (max-width: 640px) {
  .lg-top { padding: 12px 16px; } .lg-marca .s, .lg-estado { display: none; }
  .lg-pie { flex-direction: column; gap: 2px; padding: 10px 16px; text-align: center; }
  .block-container { padding: 84px 16px 96px !important; }
  [data-testid="stForm"] { padding: 24px 20px 24px !important; }
  .lg-ruta { padding: 10px 12px; gap: 8px; } .lg-tramo { gap: 4px; } .lg-tramo .l { min-width: 6px; }
}
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def aplicar_estilos():
    css = _CSS.replace("__PERSONA__", _PERSONA).replace("__CANDADO__", _CANDADO)
    _md(f"<style>{css}</style>")


def barra_superior():
    _md(f'<div class="lg-top"><div class="lg-marca"><div class="logo">{_ico("directions_bus")}</div>'
        f'<div><div class="n">{_esc(MARCA)}</div><div class="s">{_esc(SUBMARCA)}</div></div></div>'
        f'<div class="lg-der"><span class="lg-estado"><span class="punto"></span>En línea</span>'
        f'<span class="lg-term">{_ico("verified_user", "fill")}<span>Terminal Oruro · {_esc(VERSION)}</span></span></div></div>')


def tarjeta_superior():
    """Foto del bus, franja de tres colores y franja de ruta (Oruro - Tarija - Bermejo)."""
    a, b, c = RUTA
    _md(f'<div class="lg-banner" style="{_foto_css()}"><div class="pie"><div>'
        f'<div class="lg-estrellas">{_ico("star", "fill") * 5}</div>'
        f'<div class="titulo">Flota {_esc(MARCA)} · {_esc(UNIDAD)}</div></div>'
        f'<span class="lg-ambar">{_esc(ANDEN)}</span></div></div>'
        f'<div class="lg-banda"><div></div><div></div><div></div></div>'
        f'<div class="lg-ruta"><div class="lg-tramo"><span class="p"></span><b>{_esc(a)}</b><span class="l"></span>'
        f'<span class="p"></span><b>{_esc(b)}</b><span class="l"></span><span class="p f"></span><b>{_esc(c)}</b></div>'
        f'<span class="lg-hora">{_ico("schedule")}{_esc(SALIDA)}</span></div>')


def titulo():
    _md('<div class="lg-tit"><h2>Iniciar sesión</h2>'
        '<p>Ingresa tus credenciales para gestionar demanda, simulaciones y decisiones del día.</p></div>')


def etiqueta(texto):
    _md(f'<div class="lg-et"><span>{_esc(texto)}</span></div>')


def etiqueta_clave():
    # El enlace es solo visual: el sistema no tiene recuperacion de clave.
    _md('<div class="lg-et"><span>Contraseña</span><a href="#recuperar">¿Olvidaste tu clave?</a></div>')


def fila_extra():
    # Solo visual: no tiene funcion en el sistema.
    _md(f'<div class="lg-fila"><span class="chk">{_ico("check_circle", "fill")}<span>Mantener sesión activa</span></span>'
        f'<span class="lg-op">{_ico("badge")}<span>Operaciones</span></span></div>')


def extras_y_pie():
    """Accesos que ofrece el sistema, nota de seguridad y pie de pantalla con fecha y hora."""
    _md(f'<div class="lg-chips"><span class="lg-chip">{_ico("analytics")}Demanda</span>'
        f'<span class="lg-chip">{_ico("query_stats")}Simulación</span>'
        f'<span class="lg-chip">{_ico("alt_route")}Decisión del día</span>'
        f'<span class="lg-chip">{_ico("history")}Historial</span></div>'
        f'<div class="lg-seg">{_ico("lock", "fill")}<span>Acceso restringido a personal autorizado · Sesión protegida</span></div>')
    # El pie va en su propio bloque: su contenedor se saca del flujo (position: fixed) y no debe contener los chips.
    _md(f'<div class="lg-pie"><span>Flota {_esc(MARCA)} · Gestión de Decisiones</span><span class="mono">{ahora_texto()}</span></div>')

