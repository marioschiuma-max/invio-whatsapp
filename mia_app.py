import streamlit as st
import pandas as pd
import urllib.parse

st.set_page_config(page_title="WhatsApp Sender PRO", layout="centered")
st.title("📲 WhatsApp Sender con Memoria")

# Inizializziamo la memoria dei messaggi inviati (se non esiste già)
if 'inviati' not in st.session_state:
    st.session_state['inviati'] = []

# 1. Messaggio Standard
st.write("### 1. Messaggio da inviare:")
msg_standard = st.text_area("Personalizza il testo ({nome} verrà sostituito col nome reale)", 
                            "Ciao {nome}, ti ricordiamo l'appuntamento.")

# 2. Caricamento File
st.write("---")
file = st.file_uploader("### 2. Carica l'Excel", type=["xlsx"])

if file:
    df = pd.read_excel(file, header=None, dtype=str).fillna("")
    
    st.write("---")
    st.subheader("🚀 ELENCO INVIO:")

    for i in range(len(df)):
        riga = df.iloc[i]
        try:
            nome = str(riga.iloc[1]).strip()
            num = str(riga.iloc[2]).replace(" ", "").replace(".0", "").strip()
            
            # Creiamo un ID unico per ogni cliente (nome + numero)
            id_cliente = f"{nome}_{num}"

            if len(num) >= 9:
                if not num.startswith("39"): num = "39" + num
                
                # Prepariamo il link
                testo_finale = msg_standard.replace("{nome}", nome)
                link = f"https://wa.me/{num}?text={urllib.parse.quote(testo_finale)}"
                
                # CREIAMO LE COLONNE: una per il tasto, una per lo stato
                col1, col2 = st.columns([3, 1])

                with col1:
                    # Se il cliente è già stato cliccato, mostriamo un tasto diverso
                    if id_cliente in st.session_state['inviati']:
                        st.link_button(f"✅ GIÀ INVIATO A {nome}", link, type="secondary")
                    else:
                        # Se viene cliccato, dobbiamo aggiungerlo alla lista degli inviati
                        # Nota: link_button non supporta on_click, quindi usiamo un trucco visivo
                        st.link_button(f"✉️ INVIA A {nome}", link, type="primary")

                with col2:
                    # Un tasto per confermare manualmente che è stato fatto
                    if st.button("Segna come fatto", key=f"btn_{i}"):
                        if id_cliente not in st.session_state['inviati']:
                            st.session_state['inviati'].append(id_cliente)
                            st.rerun() # Ricarica la pagina per mostrare il segno verde
                
                if id_cliente in st.session_state['inviati']:
                    st.caption(f"🏁 Messaggio per {nome} completato.")
                
                st.write("---")
        except:
            continue

    # Tasto per resettare tutto
    if st.button("Svuota memoria inviati"):
        st.session_state['inviati'] = []
        st.rerun()