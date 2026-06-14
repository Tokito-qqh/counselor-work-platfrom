from flask import Flask, send_from_directory, redirect
import os

app = Flask(__name__)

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

# 处理 dashboard.html 路径重定向
@app.route('/dashboard.html')
def dashboard():
    return redirect('/frontend/dashboard.html')

# 简单的测试路由
@app.route('/test')
def test():
    return 'Hello, World!'

if __name__ == '__main__':
    print('Starting server...')
    try:
        app.run(debug=True, port=5002, use_reloader=False)
    except Exception as e:
        print('Error starting server:', str(e))
        import traceback
        traceback.print_exc()