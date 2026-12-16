# 🛡️ FraudShield AI

### Intelligent Multi-Agent Fraud Detection System

FraudShield AI is a machine-learning-based transaction monitoring system designed to identify suspicious financial transactions and maintain contextual fraud knowledge using Meko.

## 🚀 Key Features

- **Machine Learning:** Fraud classification using an ONNX model.
- **Transaction Monitoring:** Monitor and manage financial transactions.
- **Meko Agent Memory:** Retrieve previous fraud patterns and store newly detected suspicious patterns.
- **Decision Traces:** View explanations behind transaction classifications.
- **Risk Scoring:** Display model-generated risk scores.
- **Dashboard:** Monitor total, fraudulent, and genuine transactions.

## 🧠 Technologies Used

- Python
- Django
- Machine Learning
- ONNX Runtime
- NumPy and Pandas
- Meko MCP
- SQLite

## ⚙️ Project Architecture

1. User submits transaction details.
2. FraudShield retrieves relevant contextual memory from Meko.
3. ONNX machine learning model evaluates the transaction.
4. The application generates a fraud classification and risk score.
5. Suspicious predictions are submitted to Meko memory.
6. The decision trace is stored and displayed on the dashboard.

## 📊 Dataset

This project uses a synthetic transaction dataset for demonstration and model training.

The predictions are experimental and should not be treated as verified real-world banking fraud decisions.

## ▶️ Run Locally

```bash
git clone https://github.com/vallamdaspurushottam225-droid/FraudShield-AI.git
cd FraudShield-AI
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required Meko API key in a local `.env` file. Never upload API keys or credentials.

Run migrations:

```bash
python manage.py migrate
```

Start the application:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## 🔐 Security

Never commit API keys, database passwords, certificates, or environment files.

## 👩‍💻 Project

**FraudShield AI — AI-powered fraud detection with contextual memory.**
