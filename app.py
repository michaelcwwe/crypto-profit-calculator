

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    error = None

    if request.method == 'POST':
        try:
            buy_price = float(request.form['buyPrice'])
            investment = float(request.form['investment'])
            sell_price = float(request.form['sellPrice'])

            if buy_price <= 0 or investment <= 0 or sell_price <= 0:
                error = "Please enter positive numbers only!"
            else:
                # Accurate Calculation
                quantity = investment / buy_price
                sell_value = quantity * sell_price
                profit = sell_value - investment

                result = {
                    "buy_price": round(buy_price, 6),
                    "investment": round(investment, 6),
                    "sell_price": round(sell_price, 6),
                    "quantity": round(quantity, 6),
                    "profit": round(profit, 6)
                }

        except:
            error = "Invalid Input!"

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
