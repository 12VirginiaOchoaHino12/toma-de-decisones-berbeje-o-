"""Pagina de inicio: panel de decisiones del dia (indicadores, pestañas de demanda y simulacion rapida).

Solo cambia la presentacion: los datos salen de las mismas funciones de analisis.py y simulacion.py.
"""
import streamlit as st
from datetime import date

import analisis
import simulacion
import ui
from comun import AZ, nueva_figura

DIAS_TEMPORADA = ["Viernes — Demanda alta", "Sábado — Fin de semana", "Día hábil estándar", "Feriado nacional"]


def mostrar(conn, usuario):
    c_tit, c_fecha, c_btn = st.columns([5, 2.2, 1.2])
    with c_tit:
        ui.encabezado("Decisiones del día y Demanda",
                      "Resumen operativo de salidas, ocupación en Oruro y corridas de simulación guardadas.")
    with c_fecha:
        ui.pildora_fecha()
    with c_btn:
        if st.button("▶ Simular", key="resumen_simular_arriba"):
            st.info("Vaya a la página Simulación del menú.")
    st.caption("Sucursal Oruro · salida Oruro–Tarija–Bermejo · Expreso El Bermejeño S.R.L.")
    solo_ok = st.checkbox("Usar solo registros con calidad OK", value=False, key="resumen_solo_ok")
    df = analisis.cargar_viajes(conn, solo_ok=solo_ok)
    if df.empty:
        st.info("Aún no hay viajes. Un administrador puede importar el Excel en la página Datos.")
        return
    r = analisis.resumen_general(df)
    corridas = simulacion.listar_corridas(conn)

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        ui.tarjeta_kpi("Pasajeros", r["pasajeros_oruro"], "Oruro (registrados)", "groups",
                       pastilla=f"{r['viajes']} viajes")
    with k2:
        ui.tarjeta_kpi("Ocupación", f"{r['ocupacion_media']:.1f}".replace(".", ",") + " %", "media", "airline_seat_recline_extra",
                       pastilla="Mín. 50 %", color="sec", barra=r["ocupacion_media"], verde=True)
    with k3:
        ui.tarjeta_kpi("Simulaciones", len(corridas), "guardadas", "query_stats", pastilla="Sintético", color="amb", ambar=True)
    with k4:
        ui.tarjeta_kpi("Por revisar", r["revisar"], "registros", "task_alt", pastilla="Calidad")

    st.write("")
    izq, der = st.columns([8.6, 3.4])
    with izq:
        with st.container(border=True, key="tarjeta_tabs"):
            with st.expander("Tablas de demanda y operación", expanded=True):
                t1, t2, t3, t4, t5 = st.tabs(["Descriptiva (Oruro)", "Ocupación por tipo", "Ocupación por mes",
                                              "Corridas guardadas", "Demora observada"])
                with t1:
                    desc = analisis.descriptiva(df)
                    ui.tabla_expandible(desc, "descriptiva", "Estadística descriptiva (Oruro)", decimales=1)
                    st.download_button("Exportar", desc.to_csv(index=False).encode("utf-8-sig"),
                                       file_name="descriptiva.csv", mime="text/csv", key="resumen_exportar")
                with t2:
                    por_tipo = (df.groupby("tipo").agg(Viajes=("codigo", "count"), Pasajeros=("pasajeros", "sum"),
                                                       ocupacion=("ocupacion", "mean")).reset_index()
                                .rename(columns={"tipo": "Tipo de hoja", "ocupacion": "Ocupación media"}))
                    ui.tabla_expandible(por_tipo, "tipo", "Ocupación por tipo de hoja", barra="Ocupación media",
                                        icono="directions_bus", decimales=1)
                with t3:
                    mes = analisis.por_mes(df)
                    fig, ax = nueva_figura()
                    ax.bar(mes["Mes"], mes["ocupacion"], color=AZ)
                    ax.axhline(50, color="#888", ls="--", lw=1)
                    ax.text(len(mes) - 0.5, 51.5, "Mínimo (50 %)", ha="right", fontsize=9, color="#555")
                    ax.set_ylabel("Ocupación (%)")
                    ax.set_ylim(0, 100)
                    ax.tick_params(axis="x", rotation=30)
                    fig.tight_layout()
                    st.pyplot(fig)
                    ui.tabla_expandible(mes.rename(columns={"viajes": "Viajes", "pasajeros": "Pasajes",
                                                            "pasajeros_oruro": "Pasajes Oruro",
                                                            "ocupacion": "Ocupación (%)"}),
                                        "mes", "Ocupación media por mes", barra="Ocupación (%)", decimales=1)
                with t4:
                    if corridas.empty:
                        st.info("Aún no hay corridas guardadas. Se guardan al comparar reglas en la página Simulación.")
                    else:
                        ui.tabla_expandible(corridas.drop(columns=["semilla"]).rename(columns={
                            "id": "Corrida", "creado": "Fecha", "usuario": "Usuario", "etiqueta": "Etiqueta",
                            "escenario": "Demanda", "capacidad": "Asientos", "nrep": "Réplicas"}),
                            "corridas", "Corridas guardadas", decimales=1)
                with t5:
                    st.write("Demora de salida observada")
                    obs = analisis.demoras_observadas(conn)
                    if obs.empty:
                        st.write("Sin salidas observadas.")
                    else:
                        ui.tabla_expandible(obs, "demora", "Demora de salida observada", decimales=1)
                        st.caption("Observación del investigador de 9 salidas (fecha exacta de cada una no registrada). "
                                   "No alcanza para probar nada; sirve solo de referencia.")
    with der:
        ui.tarjeta_bus("Salida Oruro–Tarija–Bermejo · citación a las 17:00.")
        with st.container(border=True, key="tarjeta_sim"):
            ui.titulo_simulacion_rapida()
            st.date_input("Fecha objetivo", value=date.today(), key="resumen_fecha_objetivo")
            st.selectbox("Día / Temporada", DIAS_TEMPORADA, key="resumen_dia_temporada")
            b1, b2 = st.columns(2)
            with b1:
                if st.button("Guardar", key="resumen_guardar_rapida"):
                    st.info("Para guardar una corrida use la página Simulación del menú.")
            with b2:
                if st.button("Simular", key="resumen_simular_rapida"):
                    st.info("Para simular use la página Simulación del menú.")

