import streamlit as st
import pandas as pd
import os
from datetime import datetime

# 1. Configuration
st.set_page_config(page_title="Sales Performance Tracker", page_icon="📊", layout="wide")

st.title("📊 Sales KPI Tracker & Historique")

# --- GESTION DE LA BASE DE DONNÉES (CSV) ---
DB_FILE = "sales_history.csv"

def load_data():
    if os.path.exists(DB_FILE):
        try:
            df = pd.read_csv(DB_FILE)
            df['Date'] = pd.to_datetime(df['Date'])
            return df
        except:
            return pd.DataFrame(columns=['Date', 'Mails', 'Appels', 'Joints', 'RDV'])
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
        'Date': date_input.
