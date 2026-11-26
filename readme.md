# ⚙️ JARVIS ITA — Mark LVII (Edizione Italiana)

Assistente AI vocale in tempo reale per **Windows, macOS e Linux**, basato sul progetto open-source [FatihMakes/Mark-LVII](https://github.com/FatihMakes/Mark-LVII) e adattato per l'uso quotidiano in **italiano**.

> **Nota sulla privacy:** le chiavi API (`config/api_keys.json`), i token OAuth e la memoria personale (`memory/long_term.json`, `memory/routines.json`) sono esclusi dal repository tramite `.gitignore`.

---

## ✨ Funzionalità principali (Edizione Italiana)

- **Interfaccia e Voce in Italiano:**
  - Interfaccia HUD tradotta in italiano (pannelli, controlli, gestione plugin, dispositivi audio, motore & provider).
  - Istruzioni di sistema configurate per rispondere sempre in italiano fin dal primo saluto.
- **Briefing iniziale personalizzato:**
  - Saluto immediato con ora locale e contesto della sessione precedente.
  - **Prezzi in tempo reale in Euro** di **Bitcoin** (CoinGecko) e **Oro** al grammo/oncia (`gold-api.com` + cambio USD/EUR).
  - **Notizie dal mondo (Daily Mail World News)** scaricate e tradotte automaticamente in italiano, mostrate nel pannello `NOTIZIE & MERCATI`.
- **Monitoraggio Token e Costi in Euro:**
  - Righe dedicate **`TOKENS`** e **`COSTO STIM.`** nel pannello `STATUS` dell'HUD per tenere sotto controllo i consumi in tempo reale durante la conversazione.
- **System Tray & Modalità Silenziosa:**
  - Chiudendo la finestra con la `X` (o dicendo *"chiuditi"*, *"nasconditi"*, *"vai nella tray"*), Jarvis resta nella **System Tray** di Windows in modalità silenziosa a **0 token**.
  - Blocco a **istanza singola** (evita aperture duplicate).
- **Attivazione Vocale ("Hey Jarvis"):**
  - Rilevamento locale offline tramite `openwakeword` (0 chiamate cloud finché è in pausa).
  - Dicendo **"Hey Jarvis"** quando è nella System Tray, Jarvis si risveglia, apre l'HUD in primo piano a tutto schermo e risponde subito in italiano.
  - Include [wake_launcher.py](wake_launcher.py) per avviare automaticamente Jarvis all'accensione di Windows anche quando l'app principale è chiusa.
- **UI Eye-Candy:**
  - Pannelli olografici con sfumature vetro ad alto contrasto, bordi neon e possibilità di cambiare tema/colore dal vivo in `⚙ → Personalizza`.

---

## 🚀 Installazione e Avvio

### 1. Requisiti
- **Python 3.10+** (consigliato Python 3.11)
- Una chiave API gratuita (o a pagamento) di **Google Gemini** ottenibile su [Google AI Studio](https://aistudio.google.com/apikey)

### 2. Installazione dipendenze
```bash
git clone https://github.com/exolon82/jarvis-ita.git
cd jarvis-ita
pip install -r requirements.txt
```

Per abilitare anche il rilevamento locale della wake word **"Hey Jarvis"**:
```bash
pip install openwakeword
```
*(Oppure clicca su `WAKE WORD: DOWNLOAD` direttamente dal menu controlli `≡` nell'interfaccia.)*

### 3. Avvio
```bash
python main.py
```
Al primo avvio ti verrà richiesta la tua chiave API di Gemini (salvata localmente in `config/api_keys.json`, mai inclusa in Git).

### 4. Launcher vocale in background (opzionale, Windows)
```bash
pythonw wake_launcher.py
```
Puoi inserire un collegamento a `pythonw wake_launcher.py` nella cartella `shell:startup` di Windows per poter aprire Jarvis pronunciando **"Hey Jarvis"** fin dall'avvio del PC.

---

## 🎙️ Comandi vocali utili per la finestra
- **"Hey Jarvis"** → Risveglia Jarvis dalla System Tray e lo porta a tutto schermo.
- **"Mostrati"** / **"Fatti vedere"** / **"Metti a tutto schermo"** → Riporta l'HUD in primo piano a tutto schermo.
- **"Chiuditi"** / **"Nasconditi"** / **"Vai nella tray"** → Riduce Jarvis nella System Tray in modalità silenziosa.
- **"Esci definitivamente"** / **"Termina il programma"** → Chiude completamente l'applicazione.

---

## 🙏 Crediti e Licenza
Basato sul progetto originale **[FatihMakes/Mark-LVII](https://github.com/FatihMakes/Mark-LVII)**.  
Rilasciato secondo i termini del file [LICENSE](LICENSE).
