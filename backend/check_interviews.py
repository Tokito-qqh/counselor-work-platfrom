from app import app, db, StudentInterview

with app.app_context():
    interviews = StudentInterview.query.all()
    print([(i.id, i.student_id, i.content) for i in interviews])
