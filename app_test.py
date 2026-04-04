from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def calculate_homa_ir(glucose, insulin):
    """HOMA-IR = (glucose * insulin) / 405"""
    return round((glucose * insulin) / 405, 2)

def hill_response(glucose, vmax=100, ec50=180, hill=4):
    """Hill equation: Vmax * (G^n) / (EC50^n + G^n)"""
    if glucose <= 0:
        return 0
    return vmax * (glucose ** hill) / (ec50 ** hill + glucose ** hill)

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    glucose = float(data.get('glucose', 180))
    insulin = float(data.get('insulin', 100))
    bmi = float(data.get('bmi', 30))
    age = int(data.get('age', 50))

    # 1. Calculate HOMA-IR
    homa_ir = calculate_homa_ir(glucose, insulin)
    
    # 2. Activation conditions: glucose > 140 AND HOMA-IR > 3.0 (أكثر انتقائية)
    if glucose > 140 and homa_ir > 3.0:
        # Use Hill equation for response
        response = hill_response(glucose, vmax=100, ec50=180, hill=4)
        response = round(response, 1)
        # Optimal dose based on response (capped at 1.2x)
        dose = round(min(1.2, response / 100 * 1.2), 2)
        treatment = "YES - LY-Circuit recommended"
        duration = 180
    else:
        response = 0
        dose = 0
        treatment = "NO - Monitor only"
        duration = 0

    return jsonify({
        'homa_ir': homa_ir,
        'response': response,
        'treatment': treatment,
        'dose': dose,
        'duration': duration,
        'glucose': glucose,
        'insulin': insulin,
        'bmi': bmi,
        'age': age
    })

if __name__ == '__main__':
    app.run(debug=True, port=5002)