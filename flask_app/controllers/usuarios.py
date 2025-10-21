from flask import render_template, request, redirect, session, flash
from models.usuario import Usuario

def login():
    if request.method == 'GET':
        return render_template('login.html')
    
    # POST - Procesar login
    data = {
        'email': request.form['email'],
        'password': request.form['password']
    }
    
    errors = Usuario.validate_login(data)
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('login.html')
    
    # Login exitoso
    user = Usuario.get_by_email(data['email'])
    session['user_id'] = user.id
    session['user_name'] = user.nombre
    return redirect('/cine')

def register():
    if request.method == 'GET':
        return render_template('register.html')
    
    # POST - Procesar registro
    data = {
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email'],
        'password': request.form['password'],
        'confirm_password': request.form['confirm_password']
    }
    
    errors = Usuario.validate_registration(data)
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('register.html', form_data=data)
    
    # Registro exitoso
    user_id = Usuario.save(data)
    session['user_id'] = user_id
    session['user_name'] = data['nombre']
    return redirect('/cine')

def logout():
    session.clear()
    return redirect('/login')
