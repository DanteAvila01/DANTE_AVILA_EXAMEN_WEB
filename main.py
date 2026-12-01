from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000
USUARIOS = {
    "juan": {"contrasena": "admin", "rol": "administrador"},
    "pepe": {"contrasena": "user", "rol": "usuario"},
}


def calcular_compra(edad, cantidad):
    if edad < 18:
        porcentaje = 0
    elif edad <= 30:
        porcentaje = 15
    else:
        porcentaje = 25

    subtotal = cantidad * PRECIO_TARRO
    descuento = subtotal * porcentaje // 100
    return subtotal, descuento, subtotal - descuento


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "GET":
        return render_template("ejercicio1.html")

    nombre = request.form.get("nombre", "").strip()
    edad = request.form.get("edad", type=int)
    cantidad = request.form.get("cantidad", type=int)

    if not nombre or edad is None or edad < 0 or cantidad is None or cantidad < 1:
        return render_template(
            "ejercicio1.html",
            error="Ingresa un nombre, una edad válida y al menos un tarro.",
        )

    subtotal, descuento, total = calcular_compra(edad, cantidad)
    return render_template(
        "ejercicio1.html",
        nombre=nombre,
        subtotal=f"{subtotal:,}".replace(",", "."),
        descuento=f"{descuento:,}".replace(",", "."),
        total=f"{total:,}".replace(",", "."),
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "GET":
        return render_template("ejercicio2.html")

    usuario = request.form.get("usuario", "").strip()
    contrasena = request.form.get("contrasena", "")
    cuenta = USUARIOS.get(usuario)

    if cuenta and cuenta["contrasena"] == contrasena:
        mensaje = f"Bienvenido {cuenta['rol']} {usuario}"
    else:
        mensaje = "El usuario y la contraseña son incorrectos"

    return render_template("resultado_acceso.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run()