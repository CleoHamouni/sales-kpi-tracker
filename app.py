import streamlit as st
import pandas as pd
import os
from datetime import datetime

# 1. Config
st.set_page_config(page_title="KPI Sales", layout="wide")

# 2. Base de donnees (CSV)
DB_FILE = "sales_stats.csv"

def get_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    return pd.DataFrame(columns=['Date', 'Mails', 'Appels', 'Joints', 'RDV'])

st.title("📊 Sales KPI Tracker")

# 3. Formulaire de saisie simplifié
st.sidebar.header("📥 Saisie Activite")
d = st.sidebar.date_input("Jour", datetime.now())
m = st.sidebar.number_input("Mails / LinkedIn", min_value=0, value=0)
a = st.sidebar.number_input("Appels passes", min_value=0, value=0)
j = st.sidebar.number_input("Contacts joints", min_value=0, value=0)
r = st.sidebar.number_input("RDV decroches", min_value=0, value=0)

if st.sidebar.button("Enregistrer"):
    # On cree une ligne de donnees propre
    new_row = pd.DataFrame([[d.strftime('%Y-%m-%d'), m, a, j, r]], 
                          columns=['Date', 'Mails', 'Appels', 'Joints', 'RDV'])
    df = get_data()
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(DB_FILE, index=False)
    st.sidebar.success("Enregistre !")
    st.rerun()

# 4. Affichage des resultats
df_history = get_data()

if not df_history.empty:
    # Calcul des totaux pour le rapport
    tot_m = df_history['Mails'].sum()
    tot_a = df_history['Appels'].sum()
    tot_j = df_history['Joints'].sum()
    tot_r = df_history['RDV'].sum()
    
    # Metriques visuelles
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Appels", int(tot_a))
    col2.metric("Total Joints", int(tot_j))
    col3.metric("Total RDV", int(tot_r))
    
    st.divider()
