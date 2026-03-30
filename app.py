from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

DB_NAME = 'datos_clientes.db'

def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute('''
        CREATE TABLE clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            correo TEXT NOT NULL,
            contrasena TEXT NOT NULL
        )
        ''')
        conn.commit()
        conn.close()

init_db()

@app.route('/')
def inicio():
    return redirect('/registro')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        correo = request.form['correo']
        contrasena = request.form['contrasena']
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("INSERT INTO clientes (correo, contrasena) VALUES (?, ?)", (correo, contrasena))
        conn.commit()
        conn.close()
        return "¡Datos almacenados correctamente! <a href='/registro'>Registrar otro</a>"
    return render_template('registro.html')

@app.route('/admin')
def admin():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT correo, contrasena FROM clientes")
    datos = c.fetchall()
    conn.close()
    tabla = "<h2>Datos Registrados</h2><table border='1'><tr><th>Correo</th><th>Contraseña</th></tr>"
    for correo, contrasena in datos:
        tabla += f"<tr><td>{correo}</td><td>{contrasena}</td></tr>"
    tabla += "</table><br><a href='/registro'>Volver a Registro</a>"
    return tabla

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)