from flask import Flask, render_template, request, redirect, url_for
from models import db, Task

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SECRET_KEY'] = 'secret'

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def login():
    return render_template("login.html")

@app.route('/tasks')
def tasks():
    items = Task.query.all()
    return render_template("tasks.html", tasks=items)

@app.route('/task/create', methods=['GET', 'POST'])
def create_task():
    if request.method == 'POST':
        title = request.form['title']
        new_task = Task(title=title)
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for('tasks'))
    return render_template("task_form.html")

@app.route('/task/update/<int:id>', methods=['GET', 'POST'])
def update_task(id):
    task = Task.query.get(id)
    if request.method == 'POST':
        task.title = request.form['title']
        db.session.commit()
        return redirect(url_for('tasks'))
    return render_template("task_form.html", task=task)

@app.route('/task/delete/<int:id>')
def delete_task(id):
    task = Task.query.get(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('tasks'))

if __name__ == "__main__":
    app.run(debug=True)
