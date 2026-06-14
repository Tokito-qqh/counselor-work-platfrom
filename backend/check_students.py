from app import app, db, Student

with app.app_context():
    students = Student.query.all()
    print([(s.id, s.name) for s in students])
