from flask import Flask, render_template, request, redirect, abort
import re

app = Flask(__name__)
tasks = []

# Security: Max task length and allowed characters
def is_valid_task(task):
    if len(task) > 200:
        return False
    if re.search(r'[<>{}]', task):
        return False
    return True

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task', '').strip()
    if task and is_valid_task(task):
        tasks.append({'text': task, 'done': False})
    return redirect('/')

@app.route('/delete/<int:i>')
def delete(i):
    if 0 <= i < len(tasks):
        tasks.pop(i)
    return redirect('/')

@app.route('/complete/<int:i>')
def complete(i):
    if 0 <= i < len(tasks):
        tasks[i]['done'] = not tasks[i]['done']
    return redirect('/')

@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)