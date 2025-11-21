from flask import Flask, render_template, request, redirect
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

db_config = {
    "host": "127.0.0.1",
    "user": "webuser",
    "password": "ronywawalu",
    "database": "cloudcontacts"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/save', methods=['POST'])
def save():
    nombre = request.form.get('nombre')
    correo = request.form.get('correo')
    telefono = request.form.get('telefono', '')

    if not nombre or not correo:
        return "Faltan datos obligatorios", 400

    try:
        with mysql.connector.connect(**db_config) as conn:
            with conn.cursor() as cursor:
                query = "INSERT INTO contacts (name, email, telefono) VALUES (%s, %s, %s)"
                cursor.execute(query, (nombre, correo, telefono))
                conn.commit()
        return redirect('/list')
    except Error as e:
        return f"Error al guardar en la base de datos: {e}"

@app.route('/list')
def contact_list():
    try:
        with mysql.connector.connect(**db_config) as conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM contacts")
                contacts = cursor.fetchall()
        return render_template('list.html', contacts=contacts)
    except Error as e:
        return f"Error al obtener contactos: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

