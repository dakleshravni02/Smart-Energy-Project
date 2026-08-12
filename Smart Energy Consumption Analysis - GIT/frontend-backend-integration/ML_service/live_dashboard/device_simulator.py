from flask import Flask, Response
from flask_cors import CORS
import json, random, time

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

devices = ["Lighting_01", "HVAC_01", "Server_01", "Elevator_01"]

@app.route('/live-data')
def live_data():
    def stream():
        while True:
            data = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "device": random.choice(devices),
                "consumption": round(random.uniform(0.5, 2.5), 2)
            }
            yield f"data:{json.dumps(data)}\n\n"
            time.sleep(3)
    return Response(stream(), mimetype="text/event-stream")

if __name__ == '__main__':
    print("✅ Starting device simulator on http://127.0.0.1:5000/live-data ...")
    app.run(debug=True, port=5000, threaded=True)
