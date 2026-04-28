from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create DB
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)')
    conn.close()

init_db()

# READ (Display)
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return render_template('index.html', users=users)

# CREATE
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn = sqlite3.connect('database.db')
        conn.execute('INSERT INTO users (name, email) VALUES (?, ?)', (name, email))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('add.html')

# UPDATE
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect('database.db')

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn.execute('UPDATE users SET name=?, email=? WHERE id=?', (name, email, id))
        conn.commit()
        conn.close()

        return redirect('/priya')

    user = conn.execute('SELECT * FROM users WHERE id=?', (id,)).fetchone()
    conn.close()

    return render_template('edit.html', user=user)

# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    conn.execute('DELETE FROM users WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)