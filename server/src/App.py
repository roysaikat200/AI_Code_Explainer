from flask import Flask, request, jsonify
from flask_cors import CORS
from Generate import generate_response

app = Flask(__name__)
CORS(app)  # Allow frontend to call this API

@app.route("/api/generate", methods=["POST"])
def generate_api():
    """
    POST endpoint to generate AI explanation for a code snippet.
    Expects JSON body: { "code": "<your code here>" }
    Returns JSON: { "response": "<AI explanation>" }
    """
    data = request.json
    user_code = data.get("code")

    if not user_code:
        return jsonify({"error": "No code provided"}), 400

    try:
        explanation = generate_response(user_code)
        return jsonify({"response": explanation})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
