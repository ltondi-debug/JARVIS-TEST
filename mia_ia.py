import os
import subprocess
from datetime import datetime
import ollama

MODELLO = "llama3.2:3b"
CARTELLA_BASE = os.path.dirname(os.path.abspath(__file__))
FILE_APPUNTI = os.path.join(CARTELLA_BASE, "appunti.txt")

def carica_appunti():
    if os.path.exists(FILE_APPUNTI):
        with open(FILE_APPUNTI, "r", encoding="utf-8") as f:
            return f.read().strip()
    return ""

def salva_chat(cronologia):
    nome_file = f"chat_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
    percorso = os.path.join(CARTELLA_BASE, nome_file)
    with open(percorso, "w", encoding="utf-8") as f:
        for msg in cronologia:
            if msg["role"] != "system":
                ruolo = "TU" if msg["role"] == "user" else "JARVIS"
                f.write(f"{ruolo}: {msg['content']}\n\n")
    return nome_file

def esegui_comando_pc(testo):
    t = testo.lower().strip()
    if t == "/ora":
        adesso = datetime.now().strftime("%d/%m/%Y - %H:%M:%S")
        print(f"\n[SISTEMA] Data e ora attuali: {adesso}\n")
        return True
    elif t == "/blocco note":
        subprocess.Popen(["notepad.exe"])
        print("\n[SISTEMA] Ho aperto il Blocco Note.\n")
        return True
    elif t == "/calcolatrice":
        subprocess.Popen(["calc.exe"])
        print("\n[SISTEMA] Ho aperto la Calcolatrice.\n")
        return True
    elif t == "/appunti":
        if not os.path.exists(FILE_APPUNTI):
            with open(FILE_APPUNTI, "w", encoding="utf-8") as f:
                f.write("Scrivi qui i tuoi appunti...\n")
        subprocess.Popen(["notepad.exe", FILE_APPUNTI])
        print("\n[SISTEMA] Ho aperto appunti.txt nel Blocco Note. Salva e usa /ricarica.\n")
        return True
    return False

def crea_sistema():
    testo_appunti = carica_appunti()
    istruzioni = (
        "Sei JARVIS, l'assistente IA personale creato da uno studente del primo anno "
        "appassionato di informatica e motori. Rispondi in italiano in modo chiaro, "
        "diretto e pratico."
    )
    if testo_appunti:
        istruzioni += (
            "\n\nHai accesso agli appunti dello studente qui sotto:\n"
            f"--- INIZIO APPUNTI ---\n{testo_appunti}\n--- FINE APPUNTI ---"
        )
    return {"role": "system", "content": istruzioni}

cronologia = [crea_sistema()]

print("=== JARVIS v2.0 (8GB + Azioni PC + Salvataggio) ===")
print("Comandi rapidi: /ora | /blocco note | /calcolatrice | /appunti | /ricarica | /salva | esci\n")

while True:
    domanda = input("Tu: ")
    cmd = domanda.lower().strip()

    if cmd in ["esci", "exit", "quit"]:
        print("IA: Alla prossima!")
        break
    elif cmd == "/salva":
        file_salvato = salva_chat(cronologia)
        print(f"\n[SISTEMA] Conversazione salvata in: {file_salvato}\n")
        continue
    elif cmd == "/ricarica":
        cronologia[0] = crea_sistema()
        print("\n[SISTEMA] Appunti ricaricati nella memoria di JARVIS!\n")
        continue
    elif esegui_comando_pc(domanda):
        continue

    cronologia.append({"role": "user", "content": domanda})
    print("\nIA: ", end="", flush=True)

    risposta_completa = ""
    flusso = ollama.chat(
        model=MODELLO,
        messages=cronologia,
        stream=True,
        keep_alive=-1,
        options={"num_predict": 500}
    )
    for pezzo in flusso:
        testo = pezzo["message"]["content"]
        print(testo, end="", flush=True)
        risposta_completa += testo

    print("\n")
    cronologia.append({"role": "assistant", "content": risposta_completa})


