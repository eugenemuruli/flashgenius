from flask import Flask, request, jsonify, render_template
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    notes = data.get("notes", "")
    cards = generate_flashcards(notes)
    
    # Save to Supabase
    headers = {
        "apikey": os.getenv("SUPABASE_KEY"),
        "Authorization": f"Bearer {os.getenv('SUPABASE_KEY')}",
        "Content-Type": "application/json"
    }
    for card in cards:
        requests.post(
            f"{os.getenv('SUPABASE_URL')}/rest/v1/flashcards",
            json=card,
            headers=headers
        )
    
    return jsonify(cards)

def generate_flashcards(text):
    prompt = f"Generate 5 quiz questions and answers from this text:\n{text}\nFormat: Q: ... A: ..."
    headers = {"Authorization": f"Bearer {os.getenv('HF_API_KEY')}"}
    data = {"inputs": prompt, "parameters": {"max_new_tokens": 200}}
    response = requests.post("https://api-inference.huggingface.co/models/gpt2", headers=headers, json=data)
    
    if response.status_code == 200:
        output = response.json()[0]["generated_text"]
        pairs = []
        lines = output.strip().split("\n")
        for line in lines:
            if "Q:" in line and "A:" in line:
                q = line.split("Q:")[1].split("A:")[0].strip()
                a = line.split("A:")[1].strip()
                pairs.append({"question": q, "answer": a})
        return pairs[:5]
    else:
        return [{"question": "Error", "answer": "Could not generate"}]

if __name__ == '__main__':
    app.run(port=5000, debug=True)