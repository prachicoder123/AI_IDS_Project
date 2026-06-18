from flask import Flask, render_template

from traffic_analyzer import get_statistics
from attack_detector import detect_attacks
from graph_generator import generate_protocol_graph
from ml_model import predict_traffic

app = Flask(__name__)

@app.route("/")
def dashboard():

    # Generate graph
    generate_protocol_graph()

    # Get traffic statistics
    stats = get_statistics()

    # AI prediction
    ai_prediction = predict_traffic()

    return render_template(
        "dashboard.html",
        stats=stats,
        ai_prediction=ai_prediction
    )

@app.route("/alerts")
def alerts():

    attack_list = detect_attacks()

    return render_template(
        "alerts.html",
        attacks=attack_list
    )

if __name__ == "__main__":
    app.run(debug=True)