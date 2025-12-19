import streamlit as st
import pandas as pd
import os
from datetime import datetime

# 1. Configuration
st.set_page_config(page_title="Sales Performance Tracker", page_icon="📊", layout="wide")

st.title("📊 Sales KPI Tracker & Historique")
st.markdown("Suivez vos actions, analysez vos taux de conversion et gardez un historique de vos succès.")

# --- GESTION DE LA BASE DE DONNÉES (CSV) ---
DB_FILE = "sales_history.csv"

def load_data():
    if os.path.exists(DB_FILE):
        df = pd.read_csv(DB_FILE)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    return pd.DataFrame(columns=['Date', 'Mails', 'Appels', 'Joints', 'RDV'])

def save_data(new_entry):
    df = load_data()
    df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
    df.to_csv(DB_FILE, index=False)
    return df

# --- SAISIE DES DONNÉES (SIDEBAR) ---
st.sidebar.header("📥 Saisie du jour")
date_input = st.sidebar.date_input("Date", datetime.now())
mails = st.sidebar.number_input("Mails / LinkedIn", min_value=0, value=0)
appels = st.sidebar.number_input("Appels passés", min_value=0, value=0)
joints = st.sidebar.number_input("Contacts joints", min_value=0, value=0)
rdv = st.sidebar.number_input("RDV décrochés", min_value=0, value=0)

if st.sidebar.button("💾 Enregistrer l'activité"):
    new_data = {
        'Date': date_input.strftime('%Y-%m-%d'),
        'Mails': mails,
        'Appels': appels,
        'Joints': joints,
        'RDV': rdv
    }
    save_data(new_data)
    st.sidebar.success("Données enregistrées !")
    st.rerun()

# --- CHARGEMENT DE L'HISTORIQUE ---
history_df = load_data()

# --- AFFICHAGE DES MÉTRIQUES (Dernière saisie) ---
if not history_df.empty:
    last_day = history_df.iloc[-1]
    
    st.subheader(f"Dernier bilan enregistré ({last_day['Date'].strftime('%d/%m/%y')})")
    m1, m2, m3, m4 = st.columns(4)
    
    # Calcul des taux
    tx_joint = (last_day['Joints'] / last_day['Appels'] * 100) if last_day['Appels'] > 0 else 0
    tx_transfo = (last_day['RDV'] / last_day['Joints'] * 100) if last_day['Joints'] > 0 else 0
    
    m1.metric("Mails", last_day['Mails'])
    m2.metric("Appels", last_day['Appels'])
    m3.metric("Taux de Joint", f"{tx_joint:.1f}%")
    m4.metric("RDV", last_day['RDV'], delta=f"{tx_transfo:.1f}% Transfo")

    st.divider()

    # --- VISUALISATION & ANALYSE ---
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader("📈 Évolution de la performance")
        # On affiche l'évolution des RDV et des Appels
        st.line_chart(history_df.set_index('Date')[['Appels', 'RDV']])
        
        st.subheader("📋 Historique complet")
        st.dataframe(history_df.sort_values(by='Date', ascending=False), use_container_width=True)

    with col_right:
        st.subheader("📝 Rapport Hebdo (Cumul)")
        # Calcul des totaux sur les 7 derniers jours
        total_mails = history_df['Mails'].sum()
        total_appels = history_df['Appels'].sum()
        total_rdv = history_df['RDV'].sum()
        
        rapport_txt = f"""--- SYNTHÈSE DES ACTIVITÉS ---
Données cumulées sur la période

VOLUME :
- Mails/LinkedIn : {total_mails}
- Appels passés : {total_appels}

RÉSULTATS :
- RDV fixés : {total_rdv}

AN
