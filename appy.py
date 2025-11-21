from flask import Flask, render_template, request, redirect
import mysql.connector
from dotenv import load_dotenv
import os
from datetime import datetime

# Cargar variables de entorno del .env
load_dotenv()

app = Flask(__name__)

# Función para conectarse a la base de datos
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )

# Página de inicio: formulario de contacto
@app.route('/', methods=['GET', 'POST'])
def index():
    error = None
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form.get('phone', '')
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO contacts (name,email,phone,created_at) VALUES (%s,%s,%s,%s)",
                (name, email, phone, datetime.now())
            )
            conn.commit()
            cursor.close()
            conn.close()
            return redirect('/contacts')
        except mysql.connector.Error as e:
            error = f"Error: {e}"
    return render_template('index.html', error=error)

# Página de lista de contactos
@app.route('/contacts')
def contacts():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('contacts.html', contacts=data)

# Ejecutar la app en puerto 5000 para evitar problemas de permisos
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

