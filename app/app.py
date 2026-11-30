import os
import time
import pymysql
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "clave-de-laboratorio")

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")


def get_conn(retries=10, delay=3):
    last_err = None
    for _ in range(retries):
        try:
            return pymysql.connect(
                host=DB_HOST, port=DB_PORT, user=DB_USER,
                password=DB_PASSWORD, database=DB_NAME,
                charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor,
            )
        except pymysql.MySQLError as e:
            last_err = e
            print(f"[app] BD no disponible, reintentando... ({e})", flush=True)
            time.sleep(delay)
    raise last_err


def init_table():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute(
            """CREATE TABLE IF NOT EXISTS productos (
                referencia VARCHAR(30) PRIMARY KEY,
                nombre_comercial VARCHAR(100) NOT NULL,
                descripcion VARCHAR(255),
                precio DECIMAL(10,2) NOT NULL
            )"""
        )
    conn.commit()
    conn.close()


@app.route("/", methods=["GET"])
def index():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM productos ORDER BY referencia")
        productos = cur.fetchall()
    conn.close()
    return render_template("index.html", productos=productos)


@app.route("/agregar", methods=["POST"])
def agregar():
    referencia = request.form["referencia"].strip()
    nombre = request.form["nombre_comercial"].strip()
    descripcion = request.form["descripcion"].strip()
    precio = request.form["precio"]
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO productos (referencia, nombre_comercial, descripcion, precio) "
                "VALUES (%s, %s, %s, %s)",
                (referencia, nombre, descripcion, precio),
            )
        conn.commit()
        conn.close()
        flash("Producto registrado correctamente.")
    except pymysql.err.IntegrityError:
        flash("Error: ya existe un producto con esa referencia.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_table()
    app.run(host="0.0.0.0", port=5000)
