from flask import Blueprint, render_template

# Blueprint principal (página inicial o de bienvenida)
main = Blueprint("main", __name__)

@main.route("/")
def inicio():
    #Ruta principal de la aplicación.
    return render_template("index.html")
