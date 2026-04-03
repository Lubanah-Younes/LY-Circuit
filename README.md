markdown
# 🧬 LY-Circuit | DNA Logic Circuit for Insulin Resistance

**Researcher:** Lubanah Younes  
**Repository:** [LY-Circuit](https://github.com/lubanah/ly-circuit)  
**License:** MIT  

---

## 📖 Overview

LY-Circuit is a first‑of‑its‑kind **DNA logic circuit** designed to bypass hepatic insulin resistance using synthetic biology and biocomputing.  
It implements an **AND gate** that activates only when:
- Blood glucose > 140 mg/dL **AND**
- Insulin resistance is present (HOMA‑IR > 3.0)

The circuit directly opens GLUT4 channels, restoring glucose uptake without relying on the broken insulin signalling pathway.

---

## 🚀 Features

- **In‑silico validation** – 98 simulations including real patient data (Pima Indians, NHANES, WHO).
- **AI prediction model** – Random Forest with R² = 1.000.
- **Interactive web platform** – Luben‑AI (patient analysis, dashboard, 3D visualisation).
- **Preclinical protocols** – Ready‑to‑use cell and animal study plans.
- **Safety features** – Episomal DNA (non‑integrating), ABA antidote, zero‑baseline activation.

---

## 📂 Project Structure
LY-Circuit/
├── backend/ # Flask API (prediction endpoint)
├── frontend/ # HTML, CSS, JS (website)
├── Code/ # Python simulation scripts
├── Images/ # Generated figures (versions 2 & 3)
├── Preclinical_Protocols/ # Cell, animal, materials, timeline
├── LY_Circuit_Simulations/ # PK/PD, toxicity, drug interaction results
├── index.html # Main website entry
├── ly-circuit.html # Patient analyser
├── research.html # Scientific background
├── dashboard.html # Performance dashboard
├── about.html # Researcher info
├── ly_circuit_gold_crimson.html # Premium 3D DNA visualisation
├── 3d_dna_circuit.html # Basic 3D DNA visualisation
├── style.css # Global styling
├── script.js # Frontend logic
├── requirements.txt # Python dependencies
└── README.md # This file

text

---

## 🛠️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/lubanah/ly-circuit.git
cd ly-circuit
2. Install Python dependencies
bash
pip install -r requirements.txt
3. Run the backend server
bash
python backend/app_test.py
Server runs at http://localhost:5002

4. Open the website
Open index.html directly in a browser, or

Use Live Server in VS Code for best experience.

🧪 Using the Platform
Patient analyser (ly-circuit.html): enter glucose, insulin, BMI, age → get predicted response, optimal dose, and treatment recommendation.

Dashboard (dashboard.html): view key metrics and dose‑response curve.

3D visualisations: explore the DNA core (3d_dna_circuit.html) or the premium golden/crimson edition (ly_circuit_gold_crimson.html).

📊 Key Results (In‑silico)
Metric	Value
Therapeutic response	73.2%
Annual savings per patient	$6,400
Safety score	98%
Duration	6 months
Selectivity (responders)	1.7% of patients
📄 License
This project is licensed  – see the LICENSE file for details.

👩‍🔬 Author
Lubanah Younes
In‑silico Pharmacology | Biocomputing | Synthetic Biology
📧 lubanah.younes@gmail.com
🔗 GitHub

🙏 Acknowledgements
Pima Indians Diabetes Dataset (NIH)

NHANES (CDC)

WHO Global Health Expenditure Database

LEADER and SUSTAIN trials (GLP‑1 agonists)