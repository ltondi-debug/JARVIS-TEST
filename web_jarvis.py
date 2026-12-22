import os
from datetime import datetime
from flask import Flask, render_template, request, Response, stream_with_context, jsonify
import ollama

app = Flask(__name__)

MODELLO = "llama3.2:1b"
CARTELLA_BASE = os.path.dirname(os.path.abspath(__file__))
FILE_APPUNTI = os.path.join(CARTELLA_BASE, "appunti.txt")

def crea_sistema():
    istruzioni = (
        "Sei JARVIS, assistente IA veloce e diretto creato da uno studente "
        "appassionato di informatica e motori. Rispondi in italiano in modo sintetico."
    )
    if os.path.exists(FILE_APPUNTI):
        with open(FILE_APPUNTI, "r", encoding="utf-8") as f:
            testo = f.read().strip()[:1500]
            if testo:
                istruzioni += f"\n\nAppunti dello studente:\n{testo}"
    return {"role": "system", "content": istruzioni}

cronologia = [crea_sistema()]

@app.route("/")
def home():
    return render_template("index.html", modello=MODELLO + " TURBO")

@app.route("/chat", methods=["POST"])
def chat():
    domanda = (request.get_json(silent=True) or {}).get("messaggio", "").strip()
    if not domanda:
        return Response("Messaggio vuoto", status=400)

    cronologia.append({"role": "user", "content": domanda})
    contesto_veloce = [cronologia[0]] + cronologia[-6:]

    def genera():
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
            risposta_completa += testo
            yield testo
        cronologia.append({"role": "assistant", "content": risposta_completa})

    return Response(stream_with_context(genera()), mimetype="text/plain")

@app.route("/reset", methods=["POST"])
def reset():
    global cronologia
    cronologia = [crea_sistema()]
    return jsonify({"stato": "ok"})

@app.route("/salva", methods=["POST"])
def salva():
    nome_file = f"chat_web_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
    percorso = os.path.join(CARTELLA_BASE, nome_file)
    with open(percorso, "w", encoding="utf-8") as f:
        for msg in cronologia:
            if msg["role"] != "system":
                ruolo = "TU" if msg["role"] == "user" else "JARVIS"
                f.write(f"{ruolo}: {msg['content']}\n\n")
    return jsonify({"file": nome_file})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
