from app import app, db
from models import StudentInterview

with app.app_context():
    print(StudentInterview.__table__.columns)
