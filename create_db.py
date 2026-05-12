import sqlite3

# Conectar o crear la base de datos
conexion = sqlite3.connect("mi_base.db")

# Crear cursor
cursor = conexion.cursor()

# Crear tabla
cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL
)
""")

print("Base de datos y tabla creadas correctamente 😎")

# Guardar cambios y cerrar
conexion.commit()
conexion.close()