import google.generativeai as genai
from flask import Flask, request, jsonify

# 🔐 Configure Gemini API key
genai.configure(api_key="AIzaSyCS4_33cwDZv0BmoxNNPtk1-RGKCdGXcu8")

# 🧠 Choose your Gemini model
model = genai.GenerativeModel("gemini-pro")

# 🚪 Initialize Flask app
app = Flask(__name__)

# 💬 Define chat endpoint
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    if not user_input:
        return jsonify({"error": "No message provided"}), 400

    # 🎯 Generate response from Gemini
    response = model.generate_content(user_input)
    return jsonify({"response": response.text})

# 🧪 Run the app locally (optional for testing)
if __name__ == "__main__":
    app.run(debug=True)