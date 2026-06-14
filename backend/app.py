from flask import Flask, send_from_directory, redirect, request
from flask_restful import Api
from flask_cors import CORS
import os

# 导入数据库对象
from extensions import db

app = Flask(__name__)

# 配置编码
app.config['JSON_AS_ASCII'] = False
app.config['DEFAULT_CHARSET'] = 'utf-8'
app.config['DEBUG'] = False

# 配置数据库（root用户密码为123456）
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:123456@localhost:3306/counselor?charset=utf8mb4'
# 配置SQLAlchemy的编码
app.config['SQLALCHEMY_ENCODING'] = 'utf-8'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 配置跨域 - 使用最简单的配置方式，允许所有来源和方法
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=False)

# 添加响应头，确保编码正确和CORS
@app.after_request
def after_request(response):
    if response.headers.get('Content-Type') and 'application/json' in response.headers.get('Content-Type'):
        response.headers['Content-Type'] = 'application/json; charset=utf-8'
    # 添加CORS头
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-Requested-With, Origin, Accept'
    response.headers['Access-Control-Max-Age'] = '86400'
    return response

# 全局处理OPTIONS请求 - 在所有路由之前
@app.before_request
def handle_options_request():
    if request.method == 'OPTIONS':
        response = app.make_response()
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-Requested-With, Origin, Accept'
        response.headers['Access-Control-Max-Age'] = '86400'
        return response

# 配置静态文件服务
@app.route('/frontend/<path:path>')
def send_frontend(path):
    return send_from_directory(os.path.join(os.path.dirname(__file__), '..', 'frontend'), path)

# 根路径重定向到登录页面
@app.route('/')
def index():
    return send_from_directory(os.path.join(os.path.dirname(__file__), '..', 'frontend'), 'login.html')

# 处理 department-leader.html 路径重定向
@app.route('/department-leader.html')
def department_leader():
    return redirect('/frontend/department-leader.html')

# 处理 login.html 路径
@app.route('/login.html')
def login():
    return send_from_directory(os.path.join(os.path.dirname(__file__), '..', 'frontend'), 'login.html')

# 处理 dashboard.html 路径重定向
@app.route('/dashboard.html')
def dashboard():
    return redirect('/frontend/dashboard.html')

# 处理 student-affairs.html 路径（学生处）
@app.route('/student-affairs.html')
def student_affairs_page():
    return redirect('/frontend/student-affairs.html')

# 简单的测试路由
@app.route('/test')
def test():
    return 'Hello, World!'

# 初始化数据库
db.init_app(app)

# 初始化API
api = Api(app)

if __name__ == '__main__':
    print('Starting server...')
    print('Flask config:', app.config)
    try:
        # 初始化数据库
        with app.app_context():
            # 必须先导入模型，否则db.create_all()不知道要创建哪些表
            from models import *
            db.create_all()
        print('Database initialized successfully')

        # 导入资源（延迟导入避免循环引用）
        from resources import (
            CounselorResource, StudentResource, ParentResource, TeacherResource,
            PlanSummaryResource, StudentInterviewResource, ParentInterviewResource,
            TeacherContactResource, ThemeMeetingResource, ClassRecordResource,
            CareerGuidanceResource, ClassAwardResource, StudentMeetingResource,
            DutyRecordResource, DepartmentLeaderCounselorResource, DepartmentLeaderStudentResource,
            DepartmentLeaderStudentInterviewResource, DepartmentLeaderParentInterviewResource,
            DepartmentLeaderTeacherContactResource,
            StudentAffairsCounselorResource, StudentAffairsStudentInterviewResource,
            StudentAffairsParentInterviewResource, StudentAffairsTeacherContactResource,
            StudentAffairsConfigResource
        )
        print('Resources imported successfully')

        # 注册资源
        api.add_resource(CounselorResource, '/api/counselors', '/api/counselors/<int:id>')
        api.add_resource(StudentResource, '/api/students', '/api/students/<int:id>')
        api.add_resource(ParentResource, '/api/parents', '/api/parents/<int:id>')
        api.add_resource(TeacherResource, '/api/teachers', '/api/teachers/<int:id>')
        api.add_resource(PlanSummaryResource, '/api/plan-summaries', '/api/plan-summaries/<int:id>')
        api.add_resource(StudentInterviewResource, '/api/student-interviews', '/api/student-interviews/<int:id>')
        api.add_resource(ParentInterviewResource, '/api/parent-interviews', '/api/parent-interviews/<int:id>')
        api.add_resource(TeacherContactResource, '/api/teacher-contacts', '/api/teacher-contacts/<int:id>')
        api.add_resource(ThemeMeetingResource, '/api/theme-meetings', '/api/theme-meetings/<int:id>')
        api.add_resource(ClassRecordResource, '/api/class-records', '/api/class-records/<int:id>')
        api.add_resource(CareerGuidanceResource, '/api/career-guidances', '/api/career-guidances/<int:id>')
        api.add_resource(ClassAwardResource, '/api/class-awards', '/api/class-awards/<int:id>')
        api.add_resource(StudentMeetingResource, '/api/student-meetings', '/api/student-meetings/<int:id>')
        api.add_resource(DutyRecordResource, '/api/duty-records', '/api/duty-records/<int:id>')

        # 系部领导模块API
        api.add_resource(DepartmentLeaderCounselorResource, '/api/dl/counselors')
        api.add_resource(DepartmentLeaderStudentResource, '/api/dl/students')
        api.add_resource(DepartmentLeaderStudentInterviewResource, '/api/dl/student-interviews')
        api.add_resource(DepartmentLeaderParentInterviewResource, '/api/dl/parent-interviews')
        api.add_resource(DepartmentLeaderTeacherContactResource, '/api/dl/teacher-contacts')

        # 学生处模块API
        api.add_resource(StudentAffairsCounselorResource, '/api/sa/counselors')
        api.add_resource(StudentAffairsStudentInterviewResource, '/api/sa/student-interviews')
        api.add_resource(StudentAffairsParentInterviewResource, '/api/sa/parent-interviews')
        api.add_resource(StudentAffairsTeacherContactResource, '/api/sa/teacher-contacts')
        api.add_resource(StudentAffairsConfigResource, '/api/sa/config')

        print('All resources registered successfully')
        print('Starting server on port 5002...')
        app.run(debug=app.config['DEBUG'], port=5002, use_reloader=False)
    except Exception as e:
        print('Error starting server:', str(e))
        import traceback
        traceback.print_exc()