import streamlit as st
import pandas as pd

from components.utils import load_config
from components.estilos import apply_global_styles
from components.dashboard import mostrar_dashboard
from components.clientes import mostrar_clientes
from components.nuevo_cliente import formulario_nuevo_cliente
from components.historial import mostrar_historial
from components.mapas import mostrar_mapa, mostrar_heatmap
from components.rutas import mostrar_rutas
from components.pdf_informes import mostrar_informes
from components.pwa import inject_pwa_support


def main():
    st.set_page_config(page_title="CRM Comercial Fernando", layout="wide")

    apply_global_styles()
    inject_pwa_support()

    cfg = load_config()
    df = pd.read_excel(cfg["excel_path"])

    st.sidebar.title("📌 Menú principal")

    menu = st.sidebar.radio(
        "Navegación",
        [
            "📊 Dashboard",
            "👥 Clientes",
            "➕ Añadir cliente",
            "📝 Historial",
            "🗺️ Mapa",
            "🔥 Heatmap",
            "🚗 Rutas",
            "📄 Informes PDF"
        ]
    )

    if menu == "📊 Dashboard":
        mostrar_dashboard(df, cfg)

    elif menu == "👥 Clientes":
        mostrar_clientes(df, cfg)

    elif menu == "➕ Añadir cliente":
        formulario_nuevo_cliente(df, cfg)

    elif menu == "📝 Historial":
        mostrar_historial(df, cfg)

    elif menu == "🗺️ Mapa":
        mostrar_mapa(df, cfg)

    elif menu == "🔥 Heatmap":
        mostrar_heatmap(df, cfg)

    elif menu == "🚗 Rutas":
        mostrar_rutas(df, cfg)

    elif menu == "📄 Informes PDF":
        mostrar_informes()


if __name__ == "__main__":
    main()


