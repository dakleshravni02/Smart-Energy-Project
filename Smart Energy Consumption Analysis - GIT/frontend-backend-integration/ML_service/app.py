from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import os, json

app = Flask(__name__, static_folder='static')
CORS(app)  # ✅ allow cross-origin requests from port 8000

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/suggestions')
def get_suggestions():
    suggestions_path = os.path.join(app.static_folder, 'suggestions.json')
    if os.path.exists(suggestions_path):
        with open(suggestions_path, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    return jsonify({"error": "Suggestions file not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
            