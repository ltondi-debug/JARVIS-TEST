J.A.R.V.I.S. — Assistente IA Locale

Assistente personale basato su intelligenza artificiale locale eseguito tramite Ollama e Python, progettato per funzionare anche su hardware modesto (8 GB di RAM) con risposte in streaming, lettura degli appunti personali e doppia interfaccia: terminale e web (accessibile anche in rete locale, ad esempio da tablet).

Caratteristiche principali

• Esecuzione locale con Ollama (llama3.2:1b): nessuna dipendenza da API cloud a pagamento per la generazione delle risposte, con ottimizzazioni per contenere l'uso di memoria (num_ctx, num_predict, keep_alive e gestione della cronologia).
• Interfaccia Web (web_jarvis.py + templates/index.html): server Flask con streaming delle risposte in tempo reale, pulsanti rapidi per lo studio sugli appunti, copia risposta, reset conversazione e salvataggio chat su file .txt.
• Interfaccia da Terminale (mia_ia.py): chat rapida da riga di comando con comandi di utilità locale (/ora, /blocco note, /calcolatrice, /appunti, /ricarica, /salva, esci).
• Studio personalizzato (appunti.txt): l'assistente può leggere i tuoi appunti per riassumerli o farti domande di ripasso.

Struttura del progetto

Mostra codice
Scarica SVG del diagramma

Requisiti

• Sistema operativo Windows
• Ollama installato e avviato in background
• Modello llama3.2:1b scaricato in locale
• Python 3 con le librerie ollama e flask

Installazione e Avvio

1. Scarica il modello IA con Ollama:bash
ollama pull llama3.2:1b
Usa il codice con cautela.
2. Installa le dipendenze Python:bash
python -m pip install ollama flask
Usa il codice con cautela.
3. Avvia l'interfaccia Web:bash
python web_jarvis.py
Usa il codice con cautela.
Apri il browser su http://127.0.0.1:5000 (oppure usa l'indirizzo IP locale mostrato nel terminale per collegarti da iPad o smartphone sulla stessa rete Wi-Fi).
4. Oppure avvia la versione da Terminale:bash
python mia_ia.py
Usa il codice con cautela.

Comandi rapidi (versione Terminale)

• /ora — Mostra data e ora attuali
• /blocco note — Apre il Blocco Note di Windows
• /calcolatrice — Apre la Calcolatrice di Windows
• /appunti — Apre appunti.txt per modificarlo
• /ricarica — Aggiorna gli appunti in memoria senza riavviare
• /salva — Esporta la conversazione in un file .txt
• esci — Chiude il programma

Obiettivi didattici

Progetto realizzato durante il primo anno delle superiori per approfondire l'uso del terminale, lo sviluppo in Python, i server web locali e l'integrazione di modelli linguistici offline su hardware consumer.
