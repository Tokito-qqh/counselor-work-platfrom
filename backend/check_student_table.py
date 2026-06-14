from app import app, db
from models import Student

with app.app_context():
    print(Student.__table__.columns)
