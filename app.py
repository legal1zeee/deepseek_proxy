from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

@app.route("/v1/chat/completions", methods=["POST"])
def proxy():
    data = request.json
    
    deepseek_payload = {
        "model": "deepseek-chat",
        "messages": data.get("messages", []),
        "temperature": data.get("temperature", 0.7)
    }

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        "https://api.deepseek.com/v1/chat/completions",
        json=deepseek_payload,
        headers=headers
    )

    resp_json = response.json()

    return jsonify({
        "id": resp_json.get("id", "deepseek-proxy"),
        "object": "chat.completion",
        "choices": [{
            "message": resp_json["choices"][0]["message"]
        }],
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
