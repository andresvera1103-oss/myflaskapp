from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Página principal
@app.route("/")
def home():
    return render_template("home.html")


# Registro de usuario
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        nombre = request.form["nombre"]

        conexion = sqlite3.connect("mi_base.db")
        cursor = conexion.cursor()

        cursor.execute("INSERT INTO usuarios (nombre) VALUES (?)", (nombre,))
        conexion.commit()
        conexion.close()

        return "Usuario registrado 😎"

    return render_template("register.html")


# Ver usuarios
@app.route("/usuarios")
def usuarios():
    conexion = sqlite3.connect("mi_base.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios")
    datos = cursor.fetchall()

    conexion.close()

    return render_template("usuarios.html", usuarios=datos)


if __name__ == "__main__":
    app.run(debug=True)