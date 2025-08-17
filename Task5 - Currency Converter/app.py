import requests
import os
from flask import Flask, render_template, request,jsonify
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

def convert_currency(amount, from_currency, to_currency):
    api_key = os.getenv("API_KEY")
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"
    response = requests.get(url)
    data = response.json()
    rates = data['conversion_rates']
    converted_amount = float(amount) * rates[to_currency]
    return round(converted_amount, 2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    data = request.json
    amount = float(data['amount'])
    from_currency = data['fromCurrency']
    to_currency = data['toCurrency']
    converted = convert_currency(amount,from_currency,to_currency)
    return jsonify({"convertedAmount":converted}) 

if __name__ == '__main__':
    app.run(debug=True)