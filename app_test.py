from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import numpy as np

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# ============================================================
# Helper functions (LY-Circuit logic)
# ============================================================
def calculate_homa_ir(glucose, insulin):
    """HOMA-IR = (glucose * insulin) / 405"""
    return round((glucose * insulin) / 405, 2)

def hill_response(glucose, vmax=100, ec50=180, hill=4):
    """Hill equation: Vmax * (G^n) / (EC50^n + G^n)"""
    if glucose <= 0:
        return 0
    return vmax * (glucose ** hill) / (ec50 ** hill + glucose ** hill)

# ============================================================
# API endpoint for prediction
# ============================================================
@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    glucose = float(data.get('glucose', 180))
    insulin = float(data.get('insulin', 100))
    bmi = float(data.get('bmi', 30))
    age = int(data.get('age', 50))

    homa_ir = calculate_homa_ir(glucose, insulin)

    if glucose > 140 and homa_ir > 3.0:
        response = hill_response(glucose, vmax=100, ec50=180, hill=4)
        response = round(response, 1)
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

# ============================================================
# Serve static files (HTML, CSS, JS, images, 3D models)
# ============================================================
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    if os.path.exists(path):
        return send_from_directory('.', path)
    else:
        return "File not found", 404

# ============================================================
# Run the app (with proper port binding for Render)
# ============================================================
if __name__ == '__main__':
    # Render provides the PORT environment variable
    port = int(os.environ.get('PORT', 5002))
    # Listen on all network interfaces
    app.run(debug=False, host='0.0.0.0', port=port)
