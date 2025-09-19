from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Enum
from database import Base
import datetime

class Expense(Base):
    __tablename__ = 'expenses'
    id = Column(Integer, primary_key=True)
    title = Column(String(80), nullable=False)
    description = Column(String(120))
    amount = Column(Float, nullable=False)
    category = Column(Enum('Food', 'Travel', 'Utilities', 'Other', name='category_types'), nullable=False)
    spent_on = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    def __repr__(self):
        return f'<Expense {self.title}>'