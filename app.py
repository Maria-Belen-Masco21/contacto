from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

# Lista global que almacena los contactos
contactos = []

# Variable para generar ids unicos
contador_id = 1

@app.route("/")
def index():
    return render_template("index.html", contactos=contactos)

# ── CREAR ──────────────────────────────────────────────
@app.route("/agregar", methods=["POST"])
def agregar():
    global contador_id

    nombre  = request.form.get("nombre")
    correo  = request.form.get("correo")
    celular = request.form.get("celular")

    # Creamos el contacto como diccionario y lo agregamos a la lista
    contacto = {
        "id"     : contador_id,
        "nombre" : nombre,
        "correo" : correo,
        "celular": celular
    }
    contactos.append(contacto)
    contador_id += 1

    return redirect(url_for("index"))

# ── EDITAR (mostrar formulario con datos actuales) ─────
@app.route("/editar/<int:contacto_id>")
def editar(contacto_id):
    # Buscamos el contacto cuyo id coincida
    contacto = None
    for c in contactos:
        if c["id"] == contacto_id:
            contacto = c
            break

    return render_template("editar.html", contacto=contacto)

# ── EDITAR (guardar cambios) ───────────────────────────
@app.route("/actualizar/<int:contacto_id>", methods=["POST"])
def actualizar(contacto_id):
    for c in contactos:
        if c["id"] == contacto_id:
            # Actualizamos solo los campos de ese contacto
            c["nombre"]  = request.form.get("nombre")
            c["correo"]  = request.form.get("correo")
            c["celular"] = request.form.get("celular")
            break

    return redirect(url_for("index"))

# ── ELIMINAR ───────────────────────────────────────────
@app.route("/eliminar/<int:contacto_id>")
def eliminar(contacto_id):
    global contactos
    contactos = [c for c in contactos if c["id"] != contacto_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
