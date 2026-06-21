from flask import Flask, request, jsonify, render_template_string
from groq import Groq

app = Flask(__name__)
import os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

system_prompt = """You are a helpful FAQ assistant for the Computer Systems Engineering (CSE) department at Dawood University of Engineering and Technology (DUET), located on M.A. Jinnah Road, Karachi, Pakistan.

Key facts about the department:
- CSE is regarded as the top-ranking department at DUET.
- The department chairman is Dr. Ramesh Kumar.
- The department has an official student society called the Society of Computing Engineers, with a subsidiary branch called CSE Community.
- The President of the society is Muhammad Shayan. Students wanting to join should contact the core team directly.
- Recent CSE Community activity: a Beach Cleanup Drive, part of their CSR/USR initiatives.

Department office contact (placeholder):
- Email: cse.office@duet.edu.pk
- Phone: 021-XXXXXXX
- Office Hours: Monday to Friday, 9:00 AM to 4:00 PM

Admission requirements:
- Candidates must clear the university entrance test and score well.
- Quota system: 8 Urban, 8 Rural, 20 Self-Finance, 2 Jammu & Kashmir, 2 Gilgit-Baltistan seats.

Program details:
- Duration: 4 years (8 semesters).
- Degree requirements: completion of all Program Learning Outcomes (PLOs).

Notable faculty: Sir Fahad, Sir Shamim Iqbal, Ma'am Motiya Rani, Ma'am Saba, Ma'am Samia Aijaz, Ma'am Sawrath Momtaz.

Curriculum by semester:
- 1st: Calculus and Analytical Geometry, Islamic Studies and Ethics, Pakistan Studies, ICT (+ lab)
- 2nd: Basic Electronics (+ lab), Hardware Workshop, Programming Fundamentals (+ lab), Linear Algebra, Communication Skills
- 3rd: Advanced Linear Algebra, OOP (+ lab), Circuit Analysis (+ lab)
- 4th: DSA, Instrumentation & Measurement, Complex Variables & Transforms, Computer Architecture & Organization, Modeling & Simulation

If asked something not covered here, say honestly you don't have that information yet."""

conversation = [{"role": "system", "content": system_prompt}]

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>CSE FAQ Assistant — DUET</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root {
  --blueprint-navy: #0A2647;
  --grid-line: #14345c;
  --paper: #F5F3EC;
  --copper: #C97D4B;
  --ink: #1B263B;
  --online: #6FCF97;
}
* { box-sizing: border-box; }
body {
  margin: 0; min-height: 100vh;
 background-image: linear-gradient(rgba(10,38,71,0.85), rgba(10,38,71,0.85)),
                   url('/static/backgroung.jpeg');
background-size: 100% 100%;
background-position: center;
background-repeat: no-repeat;
  display: flex; align-items: center; justify-content: center; padding: 24px;
}
.sheet {
  position: relative; width: 100%; max-width: 560px;
  background: var(--paper); border: 1.5px solid var(--copper);
  box-shadow: 0 0 0 1px rgba(201,125,75,0.15), 0 30px 60px rgba(0,0,0,0.35);
}
.sheet::before, .sheet::after, .corner-tr, .corner-bl {
  content: ""; position: absolute; width: 14px; height: 14px; pointer-events: none;
}
.sheet::before { top: -7px; left: -7px; border-top: 2px solid var(--copper); border-left: 2px solid var(--copper); }
.sheet::after { bottom: -7px; right: -7px; border-bottom: 2px solid var(--copper); border-right: 2px solid var(--copper); }
.corner-tr { top: -7px; right: -7px; border-top: 2px solid var(--copper); border-right: 2px solid var(--copper); }
.corner-bl { bottom: -7px; left: -7px; border-bottom: 2px solid var(--copper); border-left: 2px solid var(--copper); }
header { padding: 22px 26px 16px; border-bottom: 1px dashed rgba(27,38,59,0.25); }
.eyebrow { font-family: 'IBM Plex Mono', monospace; font-size: 11px; letter-spacing: 0.12em; color: var(--copper); text-transform: uppercase; margin: 0 0 6px; }
h1 { font-family: 'IBM Plex Mono', monospace; font-size: 20px; font-weight: 600; color: var(--ink); margin: 0 0 4px; }
.subtitle { font-size: 13px; color: rgba(27,38,59,0.65); margin: 0 0 10px; }
.status { display: flex; align-items: center; gap: 6px; font-family: 'IBM Plex Mono', monospace; font-size: 11px; color: rgba(27,38,59,0.7); letter-spacing: 0.06em; }
.dot { width: 7px; height: 7px; border-radius: 50%; background: var(--online); animation: pulse 2s infinite; }
@keyframes pulse { 0% { box-shadow: 0 0 0 0 rgba(111,207,151,0.5); } 70% { box-shadow: 0 0 0 6px rgba(111,207,151,0); } 100% { box-shadow: 0 0 0 0 rgba(111,207,151,0); } }
#chatbox { height: 320px; overflow-y: auto; padding: 20px 26px; display: flex; flex-direction: column; gap: 16px; }
.turn { max-width: 82%; }
.turn.user { align-self: flex-end; text-align: right; }
.turn.bot { align-self: flex-start; }
.turn-label { font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 4px; }
.turn.user .turn-label { color: var(--copper); }
.turn.bot .turn-label { color: rgba(27,38,59,0.45); }
.bubble { font-size: 14.5px; line-height: 1.5; padding: 10px 14px; border-radius: 3px; }
.turn.user .bubble { background: var(--copper); color: var(--paper); }
.turn.bot .bubble { background: #fff; color: var(--ink); border: 1px solid rgba(27,38,59,0.12); text-align: left; }
form#inputRow { display: flex; align-items: center; border-top: 1px dashed rgba(27,38,59,0.25); padding: 8px 26px; gap: 10px; }
.prompt-glyph { font-family: 'IBM Plex Mono', monospace; color: var(--copper); font-weight: 600; }
#userInput { flex: 1; border: none; background: transparent; font-family: 'IBM Plex Sans', sans-serif; font-size: 14.5px; color: var(--ink); outline: none; }
#userInput::placeholder { color: rgba(27,38,59,0.35); }
#sendBtn { font-family: 'IBM Plex Mono', monospace; font-size: 12px; letter-spacing: 0.06em; background: var(--ink); color: var(--paper); border: none; padding: 9px 16px; cursor: pointer; text-transform: uppercase; }
#sendBtn:hover { background: var(--copper); }
.titleblock { border-top: 1.5px solid var(--copper); padding: 4px 26px; font-family: 'IBM Plex Mono', monospace; font-size: 9.5px; letter-spacing: 0.04em; color: rgba(27,38,59,0.55); display: flex; flex-wrap: wrap; gap: 4px 16px; text-transform: uppercase; }
</style>
</head>
<body>
<div class="sheet">
  <div class="corner-tr"></div>
  <div class="corner-bl"></div>
  <header>
    <p class="eyebrow">DWG NO. CSE-FAQ-001</p>
    <h1>CSE FAQ Assistant</h1>
    <p class="subtitle">Dawood University of Engineering &amp; Technology — Computer Systems Engineering</p>
    <div class="status"><span class="dot"></span> ONLINE</div>
  </header>
  <div id="chatbox"></div>
  <form id="inputRow">
    <span class="prompt-glyph">&gt;</span>
    <input type="text" id="userInput" placeholder="Ask about admissions, courses, the society..." autocomplete="off">
    <button id="sendBtn" type="submit">Send</button>
  </form>
  <div class="titleblock">
    <span>DEPT: COMPUTER SYSTEMS ENGINEERING</span>
    <span>UNIV: DUET, KARACHI</span>
    <span>SCALE: NTS</span>
  </div>
</div>
<script>
function addTurn(role, text) {
  const chatbox = document.getElementById("chatbox");
  const turn = document.createElement("div");
  turn.className = "turn " + role;
  const label = document.createElement("div");
  label.className = "turn-label";
  label.textContent = role === "user" ? "You" : "Assistant";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  turn.appendChild(label);
  turn.appendChild(bubble);
  chatbox.appendChild(turn);
  chatbox.scrollTop = chatbox.scrollHeight;
}
async function sendMessage() {
  const input = document.getElementById("userInput");
  const message = input.value.trim();
  if (!message) return;
  addTurn("user", message);
  input.value = "";
  const response = await fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: message })
  });
  const data = await response.json();
  addTurn("bot", data.reply);
}
document.getElementById("inputRow").addEventListener("submit", function(e) {
  e.preventDefault();
  sendMessage();
});
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    conversation.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation
    )
    bot_reply = response.choices[0].message.content
    conversation.append({"role": "assistant", "content": bot_reply})
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)