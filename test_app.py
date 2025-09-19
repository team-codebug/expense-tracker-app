
import pytest
from app import app
from database import db_session, init_db
from models import Expense
from datetime import date

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            init_db()
            yield client
            db_session.remove()

def test_create_expense(client):
    """Test creating a new expense."""
    response = client.post('/add', data={
        'title': 'Test Expense',
        'amount': '10.50',
        'category': 'Food',
        'description': 'This is a test expense.',
        'date': '2025-09-19'
    }, follow_redirects=True)
    assert response.status_code == 200
    expense = Expense.query.filter_by(title='Test Expense').first()
    assert expense is not None
    assert expense.amount == 10.50
    assert expense.category == 'Food'
    assert expense.description == 'This is a test expense.'
    assert expense.spent_on == date(2025, 9, 19)

def test_update_expense(client):
    """Test updating an existing expense."""
    # First, create an expense to update
    expense = Expense(title='Original Title', amount=15.00, category='Travel', description='Original description.', spent_on=date(2025, 9, 19))
    db_session.add(expense)
    db_session.commit()

    # Now, update the expense
    response = client.post(f'/edit/{expense.id}', data={
        'title': 'Updated Title',
        'amount': '20.00',
        'description': 'Updated description.'
    }, follow_redirects=True)
    assert response.status_code == 200
    updated_expense = db_session.get(Expense, expense.id)
    assert updated_expense.title == 'Updated Title'
    assert updated_expense.amount == 20.00
    assert updated_expense.description == 'Updated description.'

def test_delete_expense(client):
    """Test deleting an existing expense."""
    # First, create an expense to delete
    expense = Expense(title='Expense to Delete', amount=5.00, category='Other', description='This expense will be deleted.', spent_on=date(2025, 9, 19))
    db_session.add(expense)
    db_session.commit()

    # Now, delete the expense
    response = client.post(f'/delete/{expense.id}', follow_redirects=True)
    assert response.status_code == 200
    deleted_expense = db_session.get(Expense, expense.id)
    assert deleted_expense is None
