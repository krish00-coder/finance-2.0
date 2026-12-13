from flask import Flask,render_template, request, redirect, url_for 
from datetime import date
import sqlite3
app = Flask(__name__)


transactions= [
        {"date": "16 Nov 2026", "category": "Salary", "amount": 300000,"type":"income"},
        {"date": "15 Nov 2026", "category": "Food", "amount": 500 ,"type":"expense"},
        {"date": "14 Nov 2026", "category": "Transport", "amount": 200, "type":"expense"},
        {"date": "13 Nov 2026", "category": "shopping", "amount": 2000 ,"type":"expense"},
        {"date": "12 Nov 2026", "category": "Entertainment", "amount": 800 ,"type":"expense"}
    ]
    

   
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/dashboard')
def dashboard():

    total_income=0
    total_expenses=0
    
    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]

        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]

    balance= total_income - total_expenses

 
    return render_template("dashboard.html", transactions=transactions,total_income=total_income,total_expenses=total_expenses,balance=balance)

@app.route('/add-transaction', methods=["GET", "POST"])
def add_transaction():
   
    if request.method == "POST":
        amount = int(request.form["amount"])
        category = request.form["category"]
        transaction_type = request.form["type"]

        if amount <= 0:
            return render_template("add_transaction.html",
                error="Amount must be greater than zero", 
                amount=amount,
                category=category,
                transaction_type=transaction_type
             ), 400

        if category.strip() == "":
            return render_template("add_transaction.html",
                error= "Category cannot be empty",
                amount=amount, 
                category=category,
                transaction_type=transaction_type

             ), 400
        

        today= date.today()

        new_transaction ={
            "date": today.strftime("%d %b %Y"),
            "category": category,
            "amount": amount,
            "type": transaction_type
        }

        transactions.append(new_transaction)
        return redirect(url_for("dashboard"))


    return render_template("add_transaction.html")
        
    


if __name__ == "__main__":
    app.run(debug=True)







