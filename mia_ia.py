import os
import subprocess
from datetime import datetime
import ollama

MODELLO = "llama3.2:1b"
CARTELLA_BASE = os.path.dirname(os.path.abspath(__file__))
FILE_APPUNTI = os.path.join(CARTELLA_BASE, "appunti.txt")

def carica_appunti():
    if os.path.exists(FILE_APPUNTI):
        with open(FILE_APPUNTI, "r", encoding="utf-8") as f:
            return f.read().strip()[:1500]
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
        print(f"\n[SISTEMA] {datetime.now().strftime('%d/%m/%Y - %H:%M:%S')}\n")
        return True
    elif t == "/blocco note":
        subprocess.Popen(["notepad.exe"])
        print("\n[SISTEMA] Blocco Note aperto.\n")
        return True
    elif t == "/calcolatrice":
        subprocess.Popen(["calc.exe"])
        print("\n[SISTEMA] Calcolatrice aperta.\n")
        return True
    elif t == "/appunti":
        if not os.path.exists(FILE_APPUNTI):
            with open(FILE_APPUNTI, "w", encoding="utf-8") as f:
                f.write("Scrivi qui i tuoi appunti...\n")
        subprocess.Popen(["notepad.exe", FILE_APPUNTI])
        print("\n[SISTEMA] Aperto appunti.txt. Salva e usa /ricarica.\n")
        return True
    return False

def crea_sistema():
    testo_appunti = carica_appunti()
    istruzioni = (
        "Sei JARVIS, assistente IA veloce e diretto creato da uno studente "
        "appassionato di informatica e motori. Rispondi in italiano in modo sintetico."
    )
    if testo_appunti:
        istruzioni += f"\n\nAppunti dello studente:\n{testo_appunti}"
    return {"role": "system", "content": istruzioni}

cronologia = [crea_sistema()]

print("=== JARVIS TURBO (8GB RAM) attivo! ===")
print("Comandi: /ora | /blocco note | /calcolatrice | /appunti | /ricarica | /salva | esci\n")

while True:
    domanda = input("Tu: ")
    cmd = domanda.lower().strip()

    if cmd in ["esci", "exit", "quit"]:
        print("IA: Alla prossima!")
        break
    elif cmd == "/salva":
        print(f"\n[SISTEMA] Salvato in: {salva_chat(cronologia)}\n")
        continue
    elif cmd == "/ricarica":
        cronologia = [crea_sistema()]
        print("\n[SISTEMA] Memoria azzerata e appunti ricaricati!\n")
        continue
    elif esegui_comando_pc(domanda):
        continue

    cronologia.append({"role": "user", "content": domanda})
    # Mantiene solo le istruzioni + gli ultimi 6 messaggi per restare velocissimo
    contesto_veloce = [cronologia[0]] + cronologia[-6:]

    print("\nIA: ", end="", flush=True)
    risposta_completa = ""
    flusso = ollama.chat(
        model=MODELLO,
        messages=contesto_veloce,
        stream=True,
        keep_alive=-1,
        options={"num_ctx": 1024, "num_predict": 300}
    )
    for pezzo in flusso:
        testo = pezzo["message"]["content"]
        print(testo, end="", flush=True)
        risposta_completa += testo

    print("\n")
    cronologia.append({"role": "assistant", "content": risposta_completa})
