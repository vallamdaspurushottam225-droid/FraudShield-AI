# 🛡️ FraudShield AI
### Context-Aware AI Fraud Detection System

FraudShield AI is a web-based fraud detection prototype that combines Machine Learning, Deep Learning model deployment, Meko contextual memory, and YugabyteDB to identify suspicious financial transactions and maintain fraud-pattern knowledge.

## 🚀 Key Features

- **AI Fraud Detection:** Uses a trained ONNX machine learning model to classify transactions.
- **Genuine Transaction Detection:** Identifies transactions classified as genuine by the model.
- **Meko Memory Integration:** Retrieves previously stored fraud patterns and saves newly detected suspicious patterns.
- **Decision Trace:** Displays model analysis, risk score, memory status, and final decision.
- **Dashboard:** Displays total transactions, fraud transactions, genuine transactions, and recent activity.
- **Cloud Database:** Uses YugabyteDB with PostgreSQL compatibility to store transaction records.

## 🛠️ Technologies Used

- Python
- Django
- Machine Learning – Scikit-learn
- ONNX Runtime
- NumPy and Pandas
- Meko Context Memory
- YugabyteDB
- PostgreSQL
- HTML and CSS

## 🧠 System Workflow

1. User enters transaction details.
2. FraudShield AI retrieves relevant previous fraud memories from Meko.
3. The ONNX model analyzes the transaction.
4. The system generates a fraud or genuine classification.
5. Suspicious patterns are submitted to Meko memory.
6. Transaction details and decision traces are stored in YugabyteDB.
7. The dashboard displays the results.

## 📊 Dataset

The project uses a synthetic dataset containing 3,000 transactions for model training and testing.

**Note:** This is an academic prototype. Synthetic data and model predictions are not verified real-world fraud indicators.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vallamdaspurushotham225-droid/FraudShield-AI.git
cd FraudShield_AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and configure your Meko API credentials and YugabyteDB connection details.

Never upload API keys, database passwords, or certificate files to GitHub.

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Start the Django server

```bash
python manage.py runserver
```

Open:

`http://127.0.0.1:8000/`

## 🔐 Security

- API keys and database credentials are stored in environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- YugabyteDB connection uses SSL configuration.

## 👩‍💻 Project Goal

To demonstrate how machine learning and contextual memory can work together to support explainable, context-aware financial fraud detection.

## 📌 Future Enhancements

- Advanced multi-agent orchestration.
- Real-world anonymized transaction datasets.
- Improved fraud pattern analysis.
- Enhanced explainability and monitoring.

---

**Developed as an AI hackathon project.**

