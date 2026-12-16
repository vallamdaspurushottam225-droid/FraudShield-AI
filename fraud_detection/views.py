
from django.shortcuts import render, redirect
from .forms import TransactionForm
from .models import Transaction
from .meko_client import get_fraud_memory, add_fraud_memory

import json
import onnxruntime as ort
import numpy as np
import os


# Load ONNX model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "fraud_model.onnx")

session = ort.InferenceSession(MODEL_PATH)


# Dashboard
def dashboard(request):

    transactions = Transaction.objects.all().order_by('-created_at')

    total_transactions = transactions.count()
    fraud_count = transactions.filter(is_fraud=True).count()
    genuine_count = transactions.filter(is_fraud=False).count()

    return render(
        request,
        'fraud_detection/index.html',
        {
            'transactions': transactions,
            'total_transactions': total_transactions,
            'fraud_count': fraud_count,
            'genuine_count': genuine_count,
        }
    )


# Add Transaction and Detect Fraud
def add_transaction(request):

    if request.method == 'POST':

        form = TransactionForm(request.POST)

        if form.is_valid():

            transaction = form.save(commit=False)

            # STEP 1: Retrieve previous fraud knowledge from Meko
            memory_query = (
                f"Find previous fraud patterns for a transaction "
                f"with amount {transaction.amount}, "
                f"type {transaction.transaction_type}, "
                f"location {transaction.location}"
            )

            try:

                memory_response = get_fraud_memory(memory_query)
                memory_data = json.loads(memory_response)

                memories = memory_data.get("results", [])

                if memories:
                    meko_context = memories[0]["memory"]
                    meko_status = "Previous fraud memory retrieved."
                else:
                    meko_context = "No previous fraud pattern found."
                    meko_status = "No matching memory found."

            except Exception as e:

                meko_context = "Meko memory unavailable."
                meko_status = "Meko retrieval failed."

                print("Meko Error:", e)


            # STEP 2: Prepare ML model inputs
            inputs = {
                "amount": np.array(
                    [[transaction.amount]], dtype=np.float32
                ),
                "transaction_type": np.array(
                    [[transaction.transaction_type]], dtype=object
                ),
                "location": np.array(
                    [[transaction.location]], dtype=object
                )
            }


            # STEP 3: Run ONNX fraud prediction
            outputs = session.run(None, inputs)

            prediction = int(outputs[0][0])
            probabilities = outputs[1][0]

            fraud_probability = float(
                probabilities.get(1, 0.0)
            )

            print("TRANSACTION AMOUNT:", transaction.amount)
            print("ML PREDICTION:", prediction)
            print("FRAUD PROBABILITY:", fraud_probability)


            # STEP 4: Save ML prediction
            transaction.is_fraud = bool(prediction)
            transaction.risk_score = fraud_probability * 100


            # STEP 5: Generate Decision Trace
            if prediction == 1:

                final_decision = "FRAUD"
                ml_reason = "ML model detected a suspicious transaction."

            else:

                final_decision = "GENUINE"
                ml_reason = "ML model classified this transaction as genuine."


            # STEP 6: Automatically save new fraud pattern to Meko
            if prediction == 1:

                new_memory = (
                    f"FraudShield AI detected a suspicious transaction. "
                    f"Amount: {transaction.amount}. "
                    f"Type: {transaction.transaction_type}. "
                    f"Location: {transaction.location}. "
                    f"Risk Score: {transaction.risk_score:.2f}%. "
                    f"This is a synthetic model prediction and requires verification."
                )

                try:
                    memory_result = add_fraud_memory(new_memory)

                    if memory_result:
                        meko_status += " New pattern submitted to Meko memory."
                    else:
                        meko_status += " Meko memory save failed."

                except Exception as e:
                    meko_status += " Meko memory save failed."
                    print("Meko Save Error:", e)


            # STEP 7: Generate Decision Trace
            decision_trace = (
                f"ML Analysis: {ml_reason} "
                f"Risk Score: {transaction.risk_score:.2f}%. "
                f"Meko Memory: {meko_status} "
                f"Context: {meko_context[:100]} "
                f"Final Decision: {final_decision}."
            )

            transaction.decision_reason = decision_trace


            # STEP 8: Save transaction
            transaction.save()

            return redirect('dashboard')


    else:

        form = TransactionForm()


    return render(
        request,
        'fraud_detection/add_transaction.html',
        {'form': form}
    )
