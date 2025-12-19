import streamlit as st
import pandas as pd
from datetime import datetime

# 1. Configuration
st.set_page_config(page_title="KPI Sales Daily", layout="wide")

st.title("📊 Sales KPI Tracker - Saisie Journalière")
st.markdown("Saisissez vos actions du jour et téléchargez votre rapport pour vos archives.")

# 2. Formulaire de saisie
with st.container():
    st.subheader("📥 Actions de la journée")
    col1, col2 = st.columns(2)
    
    with col1:
        date_sel = st.date_input("Date", datetime.now())
        mails = st.number_input("Mails / LinkedIn envoyés", min_value=0, step=1)
        appels = st.number_input("Appels passés", min_value=0, step=1)
    
    with col2:
        joints = st.number_input("Contacts joints (réels)", min_value=0, step=1)
        rdv = st.number_input("RDV décrochés", min_value=0, step=1)
        commentaires = st.text_area("Notes / Faits marquants", placeholder="ex: Client X intéressé par profil Java...")

# 3. Calculs rapides de performance
st.divider()
st.subheader("⚡ Performance du jour")
m1, m2, m3 = st.columns(3)

tx_joint = (joints / appels * 100) if appels > 0 else 0
tx_transfo = (rdv / joints * 100) if joints > 0 else 0

m1.metric("Volume Appels", appels)
m2.metric("Taux de Joint", f"{tx_joint:.1f}%")
m3.metric("Efficacité (RDV/Joints)", f"{tx_transfo:.1f}%")

# 4. Génération du fichier de sauvegarde
# On crée un petit tableau avec les données du jour
data_to_save = {
    "Date": [date_sel.strftime("%d/%m/%Y")],
    "Mails": [mails],
    "Appels": [appels],
    "Joints": [joints],
    "RDV": [rdv],
    "Commentaires": [commentaires]
}
df_day = pd.DataFrame(data_to_save)

# Conversion du DataFrame en CSV pour le téléchargement
csv = df_day.to_csv(index=False).encode('utf-8')

st.divider()
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("💾 Sauvegarde locale")
    st.info("Cliquez sur le bouton ci-dessous pour enregistrer ce bilan sur votre ordinateur.")
    
    # Bouton de téléchargement
    st.download_button(
        label="📥 Télécharger le rapport du jour (.csv)",
        data=csv,
        file_name=f"KPI_Sales_{date_sel.strftime('%Y-%m-%d')}.csv",
        mime="text/csv",
    )

with col_right:
    st.subheader("📝 Synthèse Salesforce")
    txt = f"--- BILAN PROSPECTION DU {date_sel.strftime('%d/%m/%Y')} ---\n"
    txt += f"Mails: {mails} | Appels: {appels} | Joints: {joints} | RDV: {rdv}\n"
    txt += f"Notes: {commentaires}\n"
    txt += "---------------------------------------"
    st.text_area("Copier pour le CRM :", txt, height=100)

st.divider()
st.caption("Conseil : Créez un dossier 'KPI_2024' sur votre ordi pour y glisser ces fichiers chaque jour.")
