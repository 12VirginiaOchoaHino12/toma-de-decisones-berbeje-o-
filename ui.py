"""Ayudantes visuales (SOLO presentacion). No contiene logica de negocio ni acceso a la base de datos.

El HTML que se envia a st.markdown va siempre en UNA sola linea (sin sangria ni lineas en blanco);
si no, Streamlit lo interpreta como bloque de codigo.
"""
import base64
import html
from datetime import datetime
from functools import lru_cache
from pathlib import Path

import pandas as pd
import streamlit as st

RAIZ = Path(__file__).resolve().parent
MARCA = "Bus Leito"                         # <- nombre de marca que se muestra
SUBMARCA_LOGIN = "Sistema de Decisiones y Flota"
SUBMARCA_MENU = "Control de Flota"
UNIDAD = "Bus Leito 26"
ANDEN = "Andén 40"
FOTO = RAIZ / "datos" / "bus.jpg"           # <- foto del bus (opcional; sin ella la franja sale en verde)

DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


def _esc(valor):
    """Escapa texto para HTML (y el signo $, que Streamlit podria tomar como formula)."""
    return html.escape(str(valor), quote=True).replace("$", "&#36;")


def _html(cadena):
    st.markdown(cadena, unsafe_allow_html=True)


def _icono(nombre, extra=""):
    return f'<span class="material-symbols-outlined {extra}" aria-hidden="true">{nombre}</span>'


def _estrellas():
    return f'<div class="estrellas">{_icono("star", "fill") * 5}</div>'


@lru_cache(maxsize=1)
def _foto_css():
    if FOTO.exists():
        datos = base64.b64encode(FOTO.read_bytes()).decode()
        return f"background-image:url('data:image/jpeg;base64,{datos}');"
    return ""


def cargar_estilos():
    css = (RAIZ / "estilos.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def fecha_corta(ahora=None):
    a = ahora or datetime.now()
    return f"{DIAS[a.weekday()]}, {a.day:02d} {MESES[a.month - 1]} {a.year}"


def ahora_texto(ahora=None):
    a = ahora or datetime.now()
    return f"{a.day:02d} {MESES[a.month - 1]} {a.year} · {a:%H:%M}"


# ============================  LOGIN  ============================
_PERSONA = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23005F3E'%3E"
            "%3Cpath d='M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z'/%3E%3C/svg%3E\")")
_CANDADO = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23005F3E'%3E"
            "%3Cpath d='M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z'/%3E%3C/svg%3E\")")

_CSS_LOGIN = """
.stApp { background: linear-gradient(135deg, #005F3E 0%, #0D7A52 50%, #006687 100%) !important; overflow: hidden; }
.stApp::before { content: ""; position: fixed; right: -96px; top: -96px; width: 384px; height: 384px; border-radius: 50%; background: #FFFFFF; opacity: .06; pointer-events: none; }
.stApp::after { content: ""; position: fixed; left: -128px; bottom: 0; width: 520px; height: 520px; border-radius: 50%; background: #D98A16; opacity: .06; pointer-events: none; }
section[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 460px !important; margin: 0 auto; padding: 120px 0 96px !important; position: relative; z-index: 1; }
.lg-top, .lg-pie { position: fixed; left: 0; right: 0; z-index: 5; display: flex; align-items: center; justify-content: space-between; padding: 16px 32px; color: #fff; }
.lg-top { top: 0; } .lg-pie { bottom: 0; font-size: 12px; font-weight: 600; letter-spacing: .2px; }
.lg-pie .mono { font-family: "Red Hat Mono", monospace; font-weight: 500; }
.lg-marca { display: flex; align-items: center; gap: 8px; }
.lg-marca .logo { width: 40px; height: 40px; border-radius: 12px; background: #005F3E; border: 1px solid rgba(255,255,255,.25); display: flex; align-items: center; justify-content: center; font-size: 22px; color: #fff; }
.lg-marca .n { font-family: "Red Hat Text", sans-serif; font-weight: 600; font-size: 16px; line-height: 22px; }
.lg-marca .s { font-size: 12px; font-weight: 600; line-height: 16px; color: #A6FFCF; }
.lg-term { display: inline-flex; align-items: center; gap: 6px; padding: 6px 14px; border-radius: 9999px; background: #005F3E; border: 1px solid rgba(255,255,255,.25); font-family: "Red Hat Mono", monospace; font-weight: 500; font-size: 12px; }
.lg-term .material-symbols-outlined { font-size: 16px; color: #D98A16; }
.lg-banner { position: relative; height: 144px; border-radius: 24px 24px 0 0; overflow: hidden; background-size: cover; background-position: center; background-color: #0D7A52; box-shadow: 0 25px 50px -12px rgba(0,0,0,.25); }
.lg-banner .titulo-foto { font-size: 16px; line-height: 22px; }
.lg-banda { display: flex; height: 4px; } .lg-banda > div:nth-child(1) { width: 60%; background: #005F3E; }
.lg-banda > div:nth-child(2) { width: 25%; background: #006687; } .lg-banda > div:nth-child(3) { width: 15%; background: #D98A16; }
[data-testid="stForm"] { margin-top: -16px; background: #FFFFFF; border: 1px solid #BEC9C0; border-top: 0; border-radius: 0 0 24px 24px; padding: 32px !important; box-shadow: 0 25px 50px -12px rgba(0,0,0,.25); }
.lg-tit h2 { margin: 0 !important; padding: 0 !important; font-size: 22px !important; line-height: 28px !important; }
.lg-tit p { margin: 4px 0 0; font-size: 14px; line-height: 20px; color: #3E4942; }
.lg-et { display: flex; align-items: center; justify-content: space-between; font-size: 12px; font-weight: 600; letter-spacing: .2px; color: #181D19; margin-bottom: -8px; }
.lg-et a { color: #006687; text-decoration: none; } .lg-et a:hover { text-decoration: underline; }
.st-key-login_usuario input, .st-key-login_clave input { padding-left: 40px !important; background-repeat: no-repeat !important; background-position: 12px center !important; background-size: 20px 20px !important; }
.st-key-login_usuario input { background-image: __PERSONA__ !important; }
.st-key-login_clave input { background-image: __CANDADO__ !important; }
[data-testid="stForm"] [data-baseweb="input"] { background: rgba(240,245,239,.6) !important; }
.lg-fila { display: flex; align-items: center; justify-content: space-between; font-size: 14px; color: #3E4942; padding-top: 4px; }
.lg-fila .chk { display: inline-flex; align-items: center; gap: 8px; } .lg-fila .chk .material-symbols-outlined { color: #005F3E; font-size: 20px; }
[data-testid="stFormSubmitButton"] > button { width: 100%; padding: 12px 20px; }
[data-testid="stFormSubmitButton"] > button p::after { content: " al panel  \\2192"; }
"""


def estilo_login():
    """Fondo verde, circulos, tarjeta y campos del login. Llamar solo en la pantalla de acceso."""
    css = _CSS_LOGIN.replace("__PERSONA__", _PERSONA).replace("__CANDADO__", _CANDADO)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def login_barra_superior():
    _html(f'<div class="lg-top"><div class="lg-marca"><div class="logo">{_icono("directions_bus")}</div>'
          f'<div><div class="n">{_esc(MARCA)}</div><div class="s">{_esc(SUBMARCA_LOGIN)}</div></div></div>'
          f'<span class="lg-term">{_icono("verified_user", "fill")}<span>Terminal Oruro · v2.4</span></span></div>')


def login_pie():
    _html(f'<div class="lg-pie"><span>Flota {_esc(MARCA)} · Gestión de Decisiones</span><span class="mono">{ahora_texto()}</span></div>')


def login_banner():
    _html(f'<div class="lg-banner" style="{_foto_css()}"><div class="pie"><div>{_estrellas()}'
          f'<div class="titulo-foto">Flota {_esc(MARCA)} · Unidad 26</div></div>'
          f'<span class="pastilla ambar">{_esc(ANDEN)}</span></div></div>'
          f'<div class="lg-banda"><div></div><div></div><div></div></div>')


def login_titulo():
    _html('<div class="lg-tit"><h2>Iniciar sesión</h2>'
          '<p>Ingresa tus credenciales para gestionar demanda, simulaciones y decisiones del día.</p></div>')


def login_etiqueta(texto):
    _html(f'<div class="lg-et"><span>{_esc(texto)}</span></div>')


def login_etiqueta_clave():
    # El enlace es solo visual: el sistema no tiene recuperacion de clave.
    _html('<div class="lg-et"><span>Contraseña</span><a href="#recuperar">¿Olvidaste tu clave?</a></div>')


def login_fila_extra():
    # Solo visual: no tiene funcion en el sistema.
    _html(f'<div class="lg-fila"><span class="chk">{_icono("check_circle", "fill")}<span>Mantener sesión activa</span></span>'
          f'<span class="pastilla borde sec">{_icono("badge")}<span>Operaciones</span></span></div>')


# ============================  BARRA LATERAL  ============================
def marca_sidebar():
    st.sidebar.markdown(
        f'<div class="marca"><div class="logo">{_icono("directions_bus")}</div>'
        f'<div><div class="nombre">{_esc(MARCA)}</div><div class="sub">{_esc(SUBMARCA_MENU)}</div></div></div>',
        unsafe_allow_html=True)


def usuario_sidebar(usuario, rol):
    partes = str(usuario).replace(".", " ").replace("_", " ").split()
    iniciales = ("".join(p[0] for p in partes[:2]) or str(usuario)[:2]).upper()
    st.sidebar.markdown(
        f'<div class="usuario-pie"><div class="avatar">{_esc(iniciales)}</div>'
        f'<div><div class="nom">{_esc(usuario)}</div><div class="rol">{_esc(rol)}</div></div></div>',
        unsafe_allow_html=True)


ICONOS_MENU = {"Resumen": "fact_check", "Decisión del día": "alt_route", "Datos": "database",
               "Demanda y ocupación": "analytics", "Simulación": "query_stats", "Historial": "history",
               "Administración": "admin_panel_settings"}


def etiqueta_menu(nombre):
    """Texto con icono para el menu (se usa como format_func del st.radio; el valor real no cambia)."""
    return f":material/{ICONOS_MENU.get(nombre, 'circle')}: {nombre}"


# ============================  PANEL  ============================
def encabezado(titulo, subtitulo):
    _html(f'<div class="enc"><h1>{_esc(titulo)}</h1><p>{_esc(subtitulo)}</p></div>')


def pildora_fecha():
    _html(f'<div style="display:flex;justify-content:flex-end"><span class="fecha-pildora">{_icono("calendar_today")}'
          f'<span>{_esc(fecha_corta())}</span></span></div>')


def tarjeta_kpi(titulo, valor, detalle="", icono="groups", pastilla="", barra=None, color="", ambar=False, verde=False):
    """Tarjeta de indicador. barra = porcentaje 0-100 (opcional). color: '', 'sec' o 'amb'."""
    p = f'<span class="pastilla{" ambar" if ambar else ""}">{_esc(pastilla)}</span>' if pastilla else ""
    b = f'<div class="barra"><div style="width:{max(0.0, min(100.0, float(barra))):.0f}%"></div></div>' if barra is not None else ""
    d = f'<span class="det">{_esc(detalle)}</span>' if detalle else ""
    _html(f'<div class="kpi"><div class="cab"><div class="tit"><span class="ico {color} material-symbols-outlined">{icono}</span>'
          f'{_esc(titulo)}</div>{p}</div><div class="val{" verde" if verde else ""}">{_esc(valor)}{d}</div>{b}</div>')


# Valores de texto conocidos que se dibujan como pastilla de color
_PILDORAS = {"OK": "ok", "Revisar": "rev", "Oruro→Bermejo": "oce", "Recorrido completo": "amb",
             "administrador": "oce", "encargada": "ok", "espero": "amb", "salio": "ok",
             "cumplida": "ok", "esperar": "amb", "tope": "rev", "todos": "oce", "baja": "ok",
             "habitual": "oce", "alta": "amb"}


def _clase_ocupacion(pct):
    return "alta" if pct >= 70 else ("media" if pct >= 50 else "baja")


def _celda(v, decimales):
    if v is None or (not isinstance(v, str) and pd.isna(v)):
        return "—"
    if isinstance(v, bool):
        return "Sí" if v else "No"
    if hasattr(v, "strftime"):
        solo_fecha = (getattr(v, "hour", 0), getattr(v, "minute", 0)) == (0, 0)
        return v.strftime("%Y-%m-%d") if solo_fecha else v.strftime("%Y-%m-%d %H:%M")
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v:.{decimales}f}".replace(".", ",")
    return str(v)


def tabla(df, barra=None, icono=None, decimales=1, altura="compacta"):
    """Dibuja un DataFrame como tabla de colores del diseno.
    barra = nombre de la columna de ocupacion (0-100): mini barra verde / ambar / roja segun el valor.
    altura: 'compacta' (alto limitado con desplazamiento), 'grande' (ventana completa) o '' (sin limite)."""
    if df is None or len(df) == 0:
        st.info("Sin datos para mostrar.")
        return
    cols = list(df.columns)
    clase_num = ' class="num"'
    es_num = {c: pd.api.types.is_numeric_dtype(df[c]) for c in cols}
    cab = "".join(f'<th scope="col"{clase_num if es_num[c] else ""}>{_esc(c)}</th>' for c in cols)
    filas = []
    for fila in zip(*[df[c].tolist() for c in cols]):
        tds = []
        for i, (c, v) in enumerate(zip(cols, fila)):
            if barra is not None and c == barra and v is not None and not pd.isna(v):
                pct = max(0.0, min(100.0, float(v)))
                k = _clase_ocupacion(pct)
                tds.append(f'<td class="num"><div class="ocup {k}"><span>{_esc(_celda(v, decimales))} %</span>'
                           f'<div class="mini"><div class="{k}" style="width:{pct:.0f}%"></div></div></div></td>')
            elif i == 0 and icono:
                tds.append(f'<td><div class="celda-icono"><span class="cuadro material-symbols-outlined">{icono}</span>'
                           f'<span>{_esc(_celda(v, decimales))}</span></div></td>')
            elif isinstance(v, str) and v in _PILDORAS:
                tds.append(f'<td><span class="pil {_PILDORAS[v]}">{_esc(v)}</span></td>')
            else:
                texto = _celda(v, decimales)
                if es_num[c]:
                    atrib = clase_num
                elif hasattr(v, "strftime") or (len(texto) >= 10 and texto[4:5] == "-" and texto[:4].isdigit()):
                    atrib = ' style="white-space:nowrap"'   # fechas: no partirlas en dos lineas
                else:
                    atrib = ""
                tds.append(f'<td{atrib}>{_esc(texto)}</td>')
        filas.append("<tr>" + "".join(tds) + "</tr>")
    _html(f'<div class="tbl-wrap {altura}"><table class="tbl"><thead><tr>{cab}</tr></thead><tbody>{"".join(filas)}</tbody></table></div>')


@st.dialog("Tabla completa", width="large")
def _dialogo_tabla(titulo, df, barra, icono, decimales):
    st.subheader(titulo)
    st.caption(f"{len(df)} filas. Desplácese dentro de la tabla; cierre con la X o la tecla Esc.")
    tabla(df, barra=barra, icono=icono, decimales=decimales, altura="grande")
    st.download_button("Descargar CSV", df.to_csv(index=False).encode("utf-8-sig"),
                       file_name="tabla.csv", mime="text/csv", key=f"descargar_{titulo}")


def tabla_expandible(df, clave, titulo, barra=None, icono=None, decimales=1):
    """Tabla con alto limitado y boton 'Ver completa' que la abre en una ventana grande."""
    if df is None or len(df) == 0:
        st.info("Sin datos para mostrar.")
        return
    _, derecha = st.columns([5, 1.6])
    with derecha:
        if st.button("⤢ Ver completa", key=f"ver_{clave}"):
            _dialogo_tabla(titulo, df, barra, icono, decimales)
    tabla(df, barra=barra, icono=icono, decimales=decimales)


def tarjeta_bus(texto):
    _html(f'<div class="bus-card"><div class="foto" style="{_foto_css()}"><div class="pie"><div>{_estrellas()}'
          f'<div class="titulo-foto">{_esc(UNIDAD)}</div></div><span class="pastilla ambar">{_esc(ANDEN)}</span></div></div>'
          f'<div class="banda3"><div></div><div></div><div></div></div>'
          f'<div class="texto">{_esc(texto)}</div></div>')


def titulo_simulacion_rapida():
    _html(f'<div class="sim-tit"><div class="sim-ico">{_icono("query_stats")}</div><div><h2>Simulación rápida</h2>'
          '<p>Define fecha y día para proyectar demanda y guardar corrida.</p></div></div>')

