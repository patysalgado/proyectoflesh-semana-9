from flask import Flask

app = Flask(__name__)

@app.route( "/" )
def home():
    return "<h1>Bienvenido a mi pagina</h1><p>Esta es una app con Flask 🚀.</p>"

@app.route("/usuario/<nombre>")
def usuario(nombre):
    return f"Bienvenido, {nombre}!"

# Ruta acerca
@app.route("/acerca")
def acerca():
    return "<h1>Acerca de la App</h1><p>Esta es una app de prueba con Flask.</p>"

# Ruta contacto
@app.route("/contacto")
def contacto():
    return "<h1>Contacto</h1><p>Correo: ejemplo@correo.com</p>"

if __name__ == "__main__":
    app.run(debug=True) 