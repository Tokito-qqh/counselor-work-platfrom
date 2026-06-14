from app import app
from extensions import db
from models import Counselor, Student, Parent, Teacher, StudentInterview, ParentInterview, TeacherContact
from datetime import date, datetime

def add_test_data():
    with app.app_context():
        print("开始添加测试数据...")
        
        # 先检查是否已有数据
        if Counselor.query.count() > 0:
            print("数据库中已有辅导员数据，跳过添加")
            return
        
        # 1. 添加辅导员
        print("添加辅导员...")
        counselor1 = Counselor(name="张老师", email="zhang@example.com", phone="13800138001", username="zhang", password="123456", department="计算机系")
        counselor2 = Counselor(name="李老师", email="li@example.com", phone="13800138002", username="li", password="123456", department="计算机系")
        db.session.add_all([counselor1, counselor2])
        db.session.commit()
        print(f"已添加 {len([counselor1, counselor2])} 个辅导员")
        
        # 2. 添加学生
        print("添加学生...")
        student1 = Student(name="王小明", student_id="2024001", gender="男", major="计算机科学与技术", class_name="计科2024-1班", counselor_id=counselor1.id)
        student2 = Student(name="李小红", student_id="2024002", gender="女", major="计算机科学与技术", class_name="计科2024-1班", counselor_id=counselor1.id)
        student3 = Student(name="张小强", student_id="2024003", gender="男", major="软件工程", class_name="软工2024-1班", counselor_id=counselor2.id)
        db.session.add_all([student1, student2, student3])
        db.session.commit()
        print(f"已添加 {len([student1, student2, student3])} 个学生")
        
        # 3. 添加家长
        print("添加家长...")
        parent1 = Parent(name="王大明", relationship="父亲", phone="13900139001", student_id=student1.id)
        parent2 = Parent(name="李美丽", relationship="母亲", phone="13900139002", student_id=student2.id)
        db.session.add_all([parent1, parent2])
        db.session.commit()
        print(f"已添加 {len([parent1, parent2])} 个家长")
        
        # 4. 添加教师
        print("添加教师...")
        teacher1 = Teacher(name="赵教授", email="zhao@example.com", phone="13700137001", subject="数据结构", department="计算机系")
        teacher2 = Teacher(name="钱老师", email="qian@example.com", phone="13700137002", subject="操作系统", department="计算机系")
        db.session.add_all([teacher1, teacher2])
        db.session.commit()
        print(f"已添加 {len([teacher1, teacher2])} 个教师")
        
        # 5. 添加学生访谈记录
        print("添加学生访谈记录...")
        interview1 = StudentInterview(
            counselor_id=counselor1.id,
            student_id=student1.id,
            interview_date=date(2024, 5, 15),
            content="询问学生学习情况，了解课程难度",
            feedback="建议加强课后辅导"
        )
        interview2 = StudentInterview(
            counselor_id=counselor1.id,
            student_id=student2.id,
            interview_date=date(2024, 5, 16),
            content="讨论职业规划和发展方向",
            feedback="鼓励学生参加实习"
        )
        interview3 = StudentInterview(
            counselor_id=counselor2.id,
            student_id=student3.id,
            interview_date=date(2024, 5, 17),
            content="了解学生适应情况",
            feedback="学生适应良好"
        )
        db.session.add_all([interview1, interview2, interview3])
        db.session.commit()
        print(f"已添加 {len([interview1, interview2, interview3])} 条学生访谈记录")
        
        # 6. 添加家校联系记录
        print("添加家校联系记录...")
        parent_interview1 = ParentInterview(
            counselor_id=counselor1.id,
            student_id=student1.id,
            parent_id=parent1.id,
            interview_date=date(2024, 5, 18),
            content="向家长反馈学生在校表现",
            feedback="家长表示会配合学校教育"
        )
        parent_interview2 = ParentInterview(
            counselor_id=counselor1.id,
            student_id=student2.id,
            parent_id=parent2.id,
            interview_date=date(2024, 5, 19),
            content="讨论学生心理健康问题",
            feedback="建议家长多关注孩子情绪变化"
        )
        db.session.add_all([parent_interview1, parent_interview2])
        db.session.commit()
        print(f"已添加 {len([parent_interview1, parent_interview2])} 条家校联系记录")
        
        # 7. 添加任课教师联系记录
        print("添加任课教师联系记录...")
        teacher_contact1 = TeacherContact(
            counselor_id=counselor1.id,
            teacher_id=teacher1.id,
            contact_date=date(2024, 5, 20),
            content="讨论王小明在数据结构课程的表现"
        )
        teacher_contact2 = TeacherContact(
            counselor_id=counselor2.id,
            teacher_id=teacher2.id,
            contact_date=date(2024, 5, 21),
            content="了解张小强在操作系统课程的学习情况"
        )
        db.session.add_all([teacher_contact1, teacher_contact2])
        db.session.commit()
        print(f"已添加 {len([teacher_contact1, teacher_contact2])} 条任课教师联系记录")
        
        print("\n✓ 测试数据添加完成！")
        print(f"\n数据统计:")
        print(f"  辅导员: {Counselor.query.count()}")
        print(f"  学生: {Student.query.count()}")
        print(f"  家长: {Parent.query.count()}")
        print(f"  教师: {Teacher.query.count()}")
        print(f"  学生访谈: {StudentInterview.query.count()}")
        print(f"  家校联系: {ParentInterview.query.count()}")
        print(f"  教师联系: {TeacherContact.query.count()}")

if __name__ == '__main__':
    try:
        add_test_data()
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
