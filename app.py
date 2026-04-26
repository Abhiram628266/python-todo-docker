from flask import Flask, render_template, request, redirect

app = Flask(__name__)
tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append({'text': task, 'done': False})
    return redirect('/')

@app.route('/delete/<int:i>')
def delete(i):
    tasks.pop(i)
    return redirect('/')

@app.route('/complete/<int:i>')
def complete(i):
    tasks[i]['done'] = not tasks[i]['done']
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)