from flask import render_template, request, redirect, session, flash, url_for
from models.peli import Pelicula
from models.comentario import Comentario

def dashboard():
    if 'user_id' not in session:
        return redirect('/login')
    
    # Obtener parámetros de búsqueda
    search = request.args.get('search', '').strip()
    year = request.args.get('year', '').strip()
    
    # Aplicar filtros
    peliculas = Pelicula.get_all()
    
    if search:
        peliculas = [p for p in peliculas if 
                    search.lower() in p.nombre.lower() or 
                    search.lower() in p.director.lower()]
    
    if year:
        try:
            year_int = int(year)
            peliculas = [p for p in peliculas if 
                        p.fecha_estreno.year == year_int]
        except ValueError:
            pass  # Si el año no es válido, ignorar el filtro
    
    return render_template('dashboard.html', peliculas=peliculas)

def nueva_pelicula():
    if 'user_id' not in session:
        return redirect('/login')
    
    if request.method == 'GET':
        return render_template('crear_peli.html')
    
    # POST - Procesar nueva película
    data = {
        'nombre': request.form['nombre'],
        'director': request.form['director'],
        'fecha_estreno': request.form['fecha_estreno'],
        'sinopsis': request.form['sinopsis'],
        'usuario_id': session['user_id']
    }
    
    errors = Pelicula.validate_pelicula(data)
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('crear_peli.html', form_data=data)
    
    # Guardar película
    Pelicula.save(data)
    flash('Película creada exitosamente', 'success')
    return redirect('/cine')

def ver_pelicula(id):
    if 'user_id' not in session:
        return redirect('/login')
    
    pelicula = Pelicula.get_by_id(id)
    if not pelicula:
        flash('Película no encontrada', 'error')
        return redirect('/cine')
    
    comentarios = Comentario.get_by_pelicula_id(id)
    return render_template('ver_peli.html', pelicula=pelicula, comentarios=comentarios)

def editar_pelicula(id):
    if 'user_id' not in session:
        return redirect('/login')
    
    pelicula = Pelicula.get_by_id(id)
    if not pelicula:
        flash('Película no encontrada', 'error')
        return redirect('/cine')
    
    # Verificar si el usuario puede editar esta película
    if not Pelicula.can_edit_delete(id, session['user_id']):
        flash('No tienes permisos para editar esta película', 'error')
        return redirect('/cine')
    
    if request.method == 'GET':
        return render_template('editar_peli.html', pelicula=pelicula)
    
    # POST - Procesar edición
    data = {
        'id': id,
        'nombre': request.form['nombre'],
        'director': request.form['director'],
        'fecha_estreno': request.form['fecha_estreno'],
        'sinopsis': request.form['sinopsis'],
        'usuario_id': session['user_id']
    }
    
    errors = Pelicula.validate_pelicula(data, exclude_id=id)
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('editar_peli.html', pelicula=pelicula, form_data=data)
    
    # Actualizar película
    Pelicula.update(data)
    flash('Película actualizada exitosamente', 'success')
    return redirect('/cine')

def eliminar_pelicula(id):
    if 'user_id' not in session:
        return redirect('/login')
    
    # Verificar si el usuario puede eliminar esta película
    if not Pelicula.can_edit_delete(id, session['user_id']):
        flash('No tienes permisos para eliminar esta película', 'error')
        return redirect('/cine')
    
    Pelicula.delete(id, session['user_id'])
    flash('Película eliminada exitosamente', 'success')
    return redirect('/cine')

def agregar_comentario():
    if 'user_id' not in session:
        return redirect('/login')
    
    if request.method == 'POST':
        pelicula_id = request.form['pelicula_id']
        pelicula = Pelicula.get_by_id(pelicula_id)
        
        # Verificar que el usuario no esté comentando su propia película
        if pelicula and pelicula.usuario_id == session['user_id']:
            flash('No puedes comentar tu propia película', 'error')
            return redirect(f'/cine/{pelicula_id}')
        
        data = {
            'contenido': request.form['contenido'],
            'usuario_id': session['user_id'],
            'pelicula_id': pelicula_id
        }
        
        errors = Comentario.validate_comentario(data)
        if errors:
            for error in errors:
                flash(error, 'error')
            return redirect(f'/cine/{pelicula_id}')
        
        # Guardar comentario
        Comentario.save(data)
        flash('Comentario agregado exitosamente', 'success')
        return redirect(f'/cine/{pelicula_id}')
    
    return redirect('/cine')

def eliminar_comentario(id):
    if 'user_id' not in session:
        return redirect('/login')
    
    comentario = Comentario.get_by_id(id)
    if not comentario:
        flash('Comentario no encontrado', 'error')
        return redirect('/cine')
    
    # Verificar si el usuario puede eliminar este comentario
    if not Comentario.can_delete(id, session['user_id']):
        flash('No tienes permisos para eliminar este comentario', 'error')
        return redirect(f'/cine/{comentario.pelicula_id}')
    
    pelicula_id = comentario.pelicula_id
    Comentario.delete(id, session['user_id'])
    flash('Comentario eliminado exitosamente', 'success')
    return redirect(f'/cine/{pelicula_id}')

def estadisticas():
    if 'user_id' not in session:
        return redirect('/login')
    
    stats = Pelicula.get_stats()
    peliculas_usuario = Pelicula.get_by_user_id(session['user_id'])
    
    return render_template('estadisticas.html', 
                         stats=stats, 
                         peliculas_usuario=peliculas_usuario)
