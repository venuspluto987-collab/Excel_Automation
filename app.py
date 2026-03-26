from flask import Flask, render_template, request, send_file, redirect
import pandas as pd
import os
import razorpay
from razorpay_utils import create_order

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Razorpay client
client = razorpay.Client(auth=("YOUR_KEY_ID", "YOUR_KEY_SECRET"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Excel processing
    df = pd.read_excel(filepath)
    summary = df.describe()

    output_path = os.path.join(OUTPUT_FOLDER, "result.xlsx")
    summary.to_excel(output_path)

    return render_template("result.html")

@app.route("/pay")
def pay():
    order = create_order(client, amount=9900)  # ₹99
    return render_template("payment.html", order=order)

@app.route("/download")
def download():
    return send_file("outputs/result.xlsx", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)