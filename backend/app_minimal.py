from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# 静态文件目录
STATIC_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'frontend')

@app.route('/')
def index():
    return send_from_directory(STATIC_FOLDER, 'login.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(STATIC_FOLDER, path)

if __name__ == '__main__':
    print('Starting minimal server...')
    try:
        app.run(debug=True, port=3000, use_reloader=False)
    except Exception as e:
        print('Error starting server:', str(e))
        import traceback
        traceback.print_exc()