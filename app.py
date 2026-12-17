
import os
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="rw">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MyPersonalAI</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f0f4fa;
    color: #17243a;
}

header {
    background: #123b70;
    color: white;
    padding: 22px;
    text-align: center;
}

header h1 { margin: 0; }

main {
    max-width: 800px;
    margin: 25px auto;
    padding: 15px;
}

.panel {
    background: white;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0 3px 15px #00000012;
}

select, textarea, button {
    width: 100%;
    padding: 13px;
    margin-top: 12px;
    border-radius: 8px;
    font-size: 16px;
}

select, textarea {
    border: 1px solid #ccd5e2;
}

textarea {
    min-height: 100px;
    resize: vertical;
}

button {
    background: #1764bd;
    color: white;
    border: none;
    cursor: pointer;
    font-weight: bold;
}

button:hover { background: #104b91; }

button:disabled {
    opacity: 0.6;
    cursor: wait;
}

#answer {
    margin-top: 20px;
    padding: 15px;
    background: #edf4ff;
    border-radius: 10px;
    white-space: pre-wrap;
    line-height: 1.6;
    min-height: 55px;
}

footer {
    text-align: center;
    color: #667085;
    padding: 20px;
}
</style>
</head>

<body>

<header>
    <h1>🤖 MyPersonalAI</h1>
    <p>Your Personal Intelligent Assistant</p>
</header>

<main>
<div class="panel">

    <h2 id="welcome">Murakaza neza kuri MyPersonalAI!</h2>

    <label id="languageLabel">Hitamo ururimi:</label>

    <select id="language" onchange="changeLanguage()">
        <option value="rw">Ikinyarwanda</option>
        <option value="en">English</option>
        <option value="fr">Français</option>
    </select>

    <h3 id="questionLabel">Wifuza ko ngufasha iki?</h3>

    <textarea id="question"
      placeholder="Andika ikibazo cyawe hano..."></textarea>

    <button id="sendButton" onclick="askAI()">
        Ohereza ikibazo
    </button>

    <div id="answer">
        Igisubizo cya MyPersonalAI kizagaragara hano.
    </div>

</div>
</main>

<footer>
© 2026 MyPersonalAI - Your smart assistant
</footer>

<script>

const translations = {
    rw: {
        welcome: "Murakaza neza kuri MyPersonalAI!",
        language: "Hitamo ururimi:",
        question: "Wifuza ko ngufasha iki?",
        placeholder: "Andika ikibazo cyawe hano...",
        send: "Ohereza ikibazo",
        waiting: "Tegereza gato, ndimo gutekereza...",
        empty: "Banza wandike ikibazo cyawe.",
        error: "Habaye ikibazo. Ongera ugerageze."
    },

    en: {
        welcome: "Welcome to MyPersonalAI!",
        language: "Choose your language:",
        question: "How can I help you?",
        placeholder: "Write your question here...",
        send: "Send question",
        waiting: "Please wait, I am thinking...",
        empty: "Please enter your question.",
        error: "An error occurred. Please try again."
    },

    fr: {
        welcome: "Bienvenue sur MyPersonalAI !",
        language: "Choisissez votre langue :",
        question: "Comment puis-je vous aider ?",
        placeholder: "Écrivez votre question ici...",
        send: "Envoyer la question",
        waiting: "Veuillez patienter, je réfléchis...",
        empty: "Veuillez écrire votre question.",
        error: "Une erreur est survenue. Réessayez."
    }
};

    
function changeLanguage() {
    const lang = document.getElementById("language").value;
    const t = translations[lang];

    document.getElementById("welcome").textContent = t.welcome;
    document.getElementById("languageLabel").textContent = t.language;
    document.getElementById("questionLabel").textContent = t.question;
    document.getElementById("question").placeholder = t.placeholder;
    document.getElementById("sendButton").textContent = t.send;
    document.getElementById("answer").textContent = "";
}

    const lang = document.getElementById("language").value;
    const t = translations[lang];

    document.getElementById("welcome").textContent = t.welcome;
    document.getElementById("languageLabel").textContent = t.language;
    document.getElementById("questionLabel").textContent = t.question;
    document.getElementById("question").placeholder = t.placeholder;
    document.getElementById("sendButton").textContent = t.send;
    document.getElementById("answer").textContent = "";
}

async function askAI() {
    const lang = document.getElementById("language").value;
    const question = document.getElementById("question").value.trim();
    const answer = document.getElementById("answer");
    const button = document.getElementById("sendButton");
    const t = translations[lang];

    if (!question) {
        answer.textContent = t.empty;
        return;
    }

    answer.textContent = t.waiting;
    button.disabled = true;

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                language: lang
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || t.error);
        }

        answer.textContent = data.answer;

    } catch (error) {
        answer.textContent = error.message || t.error;

    } finally {
        button.disabled = false;
    }
}

</script>
</body>
</html>
"""


# HOME PAGE
@app.route("/")
def home():
    return render_template_string(HTML)


# GEMINI AI API
@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()
    language = data.get("language", "rw")

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        return jsonify({
            "error": "GEMINI_API_KEY ntibonetse muri Render."
        }), 503

    try:
        from google import genai

        client = genai.Client(api_key=api_key)

        languages = {
            "rw": "Kinyarwanda",
            "en": "English",
            "fr": "French"
        }

        response = client.models.generate_content(
       model="gemini-3.5-flash-lite",
            contents=(
                "You are MyPersonalAI, a helpful intelligent "
                "personal assistant. "
                "Always answer in "
                + languages.get(language, "Kinyarwanda")
                + ". Help with general questions, education, "
                "technology and office work.\n\n"
                + question
            )
        )

        answer = response.text

        if not answer:
            answer = "AI ntiyatanze igisubizo. Ongera ugerageze."

        return jsonify({
            "answer": answer
        })

    except Exception:
        app.logger.exception("Gemini AI request failed")

        return jsonify({
            "error": "MyPersonalAI ntishoboye gusubiza ubu. Ongera ugerageze."
        }), 500
