from flask import Flask, render_template, request, redirect, url_for, flash
from database import db_session, init_db
from models import Expense
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'supersecretkey'

@app.route('/')
def index():
    expenses = Expense.query.all()
    return render_template('index.html', expenses=expenses)

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        amount = float(request.form['amount'])
        category = request.form['category']
        date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
        
        new_expense = Expense(
            title=title,
            description=description,
            amount=amount,
            category=category,
            spent_on=date
        )
        
        db_session.add(new_expense)
        db_session.commit()
        flash('Expense added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    expense = db_session.get(Expense, id)
    if request.method == 'POST':
        expense.title = request.form['title']
        expense.description = request.form['description']
        expense.amount = float(request.form['amount'])
        
        db_session.commit()
        flash('Expense updated successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('edit.html', expense=expense)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id):
    expense = db_session.get(Expense, id)
    db_session.delete(expense)
    db_session.commit()
    flash('Expense deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.teardown_appcontext
def shutdown_session(exception=None):
    db_session.remove()

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
