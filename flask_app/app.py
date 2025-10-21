from flask import Flask, session, redirect, render_template, request, flash
from controllers import usuarios as usuarios_controller
from controllers.pelis import dashboard, nueva_pelicula, ver_pelicula, editar_pelicula, eliminar_pelicula, agregar_comentario, eliminar_comentario, estadisticas

#Punto de entrada de la aplicación

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_muy_segura_aqui_2024'  # Cambia esto por una clave segura en producción

# Rutas de autenticación
app.route('/login', methods=['GET', 'POST'])(usuarios_controller.login)
app.route('/register', methods=['GET', 'POST'])(usuarios_controller.register)
app.route('/logout')(usuarios_controller.logout)

# Ruta principal - redirige al dashboard
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect('/cine')
    return redirect('/login')

# Rutas del dashboard y películas
app.route('/cine')(dashboard)
app.route('/cine/nueva', methods=['GET', 'POST'])(nueva_pelicula)
app.route('/cine/<int:id>')(ver_pelicula)
app.route('/cine/editar/<int:id>', methods=['GET', 'POST'])(editar_pelicula)
app.route('/cine/eliminar/<int:id>')(eliminar_pelicula)

# Rutas de comentarios
app.route('/cine/comentario', methods=['POST'])(agregar_comentario)
app.route('/cine/comentario/eliminar/<int:id>', methods=['POST'])(eliminar_comentario)

# Ruta de estadísticas
app.route('/cine/estadisticas')(estadisticas)

if __name__ == "__main__":
    app.run(debug=True)