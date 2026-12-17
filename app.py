from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.jsonify

    # -------------------------------
    # 📥 INPUT DATA
    # -------------------------------
    income = float(data['ApplicantIncome'])
    co_income = float(data['CoapplicantIncome'])
    loan = float(data['LoanAmount'])
    credit = int(data['Credit_History'])
    dependents = int(data['Dependents'])

    total_income = income + co_income

    # -------------------------------
    # 🧠 SMART BANK LOGIC
    # -------------------------------
    score = 0

    # 1️⃣ Credit History (Most important)
    if credit == 1:
        score += 40
    else:
        score -= 40

    # 2️⃣ Income vs Loan Ratio
    if loan > 0:
        ratio = total_income / loan
    else:
        ratio = 0

    if ratio > 5:
        score += 30
    elif ratio > 2:
        score += 15
    else:
        score -= 20

    # 3️⃣ Income strength
    if total_income > 100000:
        score += 20
    elif total_income > 50000:
        score += 10
    else:
        score -= 10

    # 4️⃣ Dependents impact
    if dependents <= 1:
        score += 10
    else:
        score -= 10

    # -------------------------------
    # 🎯 FINAL DECISION
    # -------------------------------
    if score >= 50:
        result = "Approved"
    else:
        result = "Rejected"

    # Probability (normalized)
    probability = max(0, min(100, score))

    # -------------------------------
    # 💬 EXPLANATION
    # -------------------------------
    if result == "Approved":
        explanation = "Approved due to strong income, good credit history, and manageable loan amount."
    else:
        if credit == 0:
            explanation = "Rejected due to poor credit history."
        elif ratio <= 2:
            explanation = "Rejected due to high loan burden compared to income."
        else:
            explanation = "Rejected due to multiple financial risk factors."

    return jsonify({
        "result": result,
        "probability": round(probability, 2),
        "explanation": explanation
    })


if __name__ == '__main__':
    app.run(debug=True)