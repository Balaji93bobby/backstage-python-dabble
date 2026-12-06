from flask import Flask, jsonify
from datetime import datetime
import socket

app = Flask(__name__)


@app.route('/api/v1/details')
def hello_world():
    now = datetime.now()
    date_time = now.strftime("%m/%d/%Y, %H:%M:%S")
    return jsonify({'hostname': socket.gethostname(), 
                    "time": date_time, 
                    "message": "Hello, New Balaji!",
                    "Deployed_on": "Kubernetes"})


@app.route("/api/v1/healthz")
def health():
    return jsonify({"status": "up"}), 200


if __name__ == '__main__':
    app.run(host="0.0.0.0")
#ci trigger v3 self hosted