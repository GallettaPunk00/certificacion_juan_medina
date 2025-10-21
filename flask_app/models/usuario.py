from config.mysqlconnection import connectToMySQL
import re
import bcrypt

class Usuario:
    def __init__(self, data):
        self.id = data.get('id')
        self.nombre = data.get('nombre')
        self.email = data.get('email')
        self.password_hash = data.get('password_hash') # Usar password_hash del campo de la BD
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM usuarios;"
        results = connectToMySQL('cinepedia_db').query_db(query)
        usuarios = []
        for row in results:
            usuarios.append(cls(row))
        return usuarios

    @classmethod
    def get_by_email(cls, email):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        data = {'email': email}
        result = connectToMySQL('cinepedia_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @classmethod
    def get_by_id(cls, id):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        data = {'id': id}
        result = connectToMySQL('cinepedia_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @classmethod
    def save(cls, data):
        query = """INSERT INTO usuarios (nombre, apellido, email, password_hash) 
                   VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password_hash)s);"""
        
        # Encriptar la contraseña
        password_hash = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
        data['password_hash'] = password_hash
        
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @staticmethod
    def validate_registration(data):
        errors = []
        
        # Validar nombre
        if len(data['nombre']) < 2:
            errors.append("El nombre debe tener al menos 2 caracteres")
        
        # Validar apellido
        if len(data['apellido']) < 2:
            errors.append("El apellido debe tener al menos 2 caracteres")
        
        # Validar email
        EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if not EMAIL_REGEX.match(data['email']):
            errors.append("El email debe tener un formato válido")
        
        # Verificar si el email ya existe
        existing_user = Usuario.get_by_email(data['email'])
        if existing_user:
            errors.append("El email ya está registrado")
        
        # Validar contraseñas
        if data['password'] != data['confirm_password']:
            errors.append("Las contraseñas no coinciden")
        
        if len(data['password']) < 8:
            errors.append("La contraseña debe tener al menos 8 caracteres")
        
        return errors

    @staticmethod
    def validate_login(data):
        errors = []
        
        # Verificar si el usuario existe
        user = Usuario.get_by_email(data['email'])
        if not user:
            errors.append("Email o contraseña incorrectos")
            return errors
        
        # Verificar la contraseña
        if not bcrypt.checkpw(data['password'].encode('utf-8'), user.password_hash):
            errors.append("Email o contraseña incorrectos")
        
        return errors