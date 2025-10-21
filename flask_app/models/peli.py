from config.mysqlconnection import connectToMySQL
from datetime import datetime

class Pelicula:
    def __init__(self, data):
        self.id = data.get('id')
        self.nombre = data.get('nombre')
        self.director = data.get('director')
        self.fecha_estreno = data.get('fecha_estreno')
        self.sinopsis = data.get('sinopsis')
        self.usuario_id = data.get('usuario_id')
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')
        # Información del usuario que creó la película         
        self.usuario_nombre = data.get('usuario_nombre', '')
        self.usuario_apellido = data.get('usuario_apellido', '')

    @classmethod
    def get_all(cls):
        query = """SELECT p.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM peliculas p 
                   JOIN usuarios u ON p.usuario_id = u.id 
                   ORDER BY p.created_at DESC;"""
        results = connectToMySQL('cinepedia_db').query_db(query)
        peliculas = []
        for row in results:
            peliculas.append(cls(row))
        return peliculas

    @classmethod
    def get_by_id(cls, id):
        query = """SELECT p.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM peliculas p 
                   JOIN usuarios u ON p.usuario_id = u.id 
                   WHERE p.id = %(id)s;"""
        data = {'id': id}
        result = connectToMySQL('cinepedia_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @classmethod
    def get_by_user_id(cls, usuario_id):
        query = """SELECT p.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM peliculas p 
                   JOIN usuarios u ON p.usuario_id = u.id 
                   WHERE p.usuario_id = %(usuario_id)s 
                   ORDER BY p.created_at DESC;"""
        data = {'usuario_id': usuario_id}
        results = MySQLConnection().query_db(query, data)
        peliculas = []
        for row in results:
            peliculas.append(cls(row))
        return peliculas

    @classmethod
    def save(cls, data):
        query = """INSERT INTO peliculas (nombre, director, fecha_estreno, sinopsis, usuario_id) 
                   VALUES (%(nombre)s, %(director)s, %(fecha_estreno)s, %(sinopsis)s, %(usuario_id)s);"""
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @classmethod
    def update(cls, data):
        query = """UPDATE peliculas 
                   SET nombre = %(nombre)s, director = %(director)s, 
                       fecha_estreno = %(fecha_estreno)s, sinopsis = %(sinopsis)s 
                   WHERE id = %(id)s AND usuario_id = %(usuario_id)s;"""
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @classmethod
    def delete(cls, id, usuario_id):
        query = "DELETE FROM peliculas WHERE id = %(id)s AND usuario_id = %(usuario_id)s;"
        data = {'id': id, 'usuario_id': usuario_id}
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @classmethod
    def get_by_name(cls, nombre, exclude_id=None):
        if exclude_id:
            query = "SELECT * FROM peliculas WHERE nombre = %(nombre)s AND id != %(exclude_id)s;"
            data = {'nombre': nombre, 'exclude_id': exclude_id}
        else:
            query = "SELECT * FROM peliculas WHERE nombre = %(nombre)s;"
            data = {'nombre': nombre}
        result = connectToMySQL('cinepedia_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @staticmethod
    def validate_pelicula(data, exclude_id=None):
        errors = []
        
        # Validar nombre
        if len(data['nombre']) < 3:
            errors.append("El nombre de la película debe tener al menos 3 caracteres")
        
        # Validar director
        if len(data['director']) < 3:
            errors.append("El nombre del director debe tener al menos 3 caracteres")
        
        # Validar sinopsis
        if len(data['sinopsis']) < 3:
            errors.append("La sinopsis debe tener al menos 3 caracteres")
        
        # Validar fecha de estreno
        if not data['fecha_estreno']:
            errors.append("La fecha de estreno es obligatoria")
        else:
            try:
                fecha = datetime.strptime(data['fecha_estreno'], '%Y-%m-%d')
                if fecha > datetime.now():
                    errors.append("La fecha de estreno no puede ser futura")
            except ValueError:
                errors.append("Formato de fecha inválido")
        
        # Validar que el nombre sea único
        existing_pelicula = Pelicula.get_by_name(data['nombre'], exclude_id)
        if existing_pelicula:
            errors.append("Ya existe una película con ese nombre")
        
        return errors

    @staticmethod
    def can_edit_delete(pelicula_id, usuario_id):
        """Verificar si el usuario puede editar o eliminar la película"""
        pelicula = Pelicula.get_by_id(pelicula_id)
        if pelicula and pelicula.usuario_id == usuario_id:
            return True
        return False

    @classmethod
    def search_by_name_director(cls, search_term):
        """Buscar películas por nombre o director"""
        query = """SELECT p.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM peliculas p 
                   JOIN usuarios u ON p.usuario_id = u.id 
                   WHERE p.nombre LIKE %(search)s OR p.director LIKE %(search)s
                   ORDER BY p.created_at DESC;"""
        data = {'search': f'%{search_term}%'}
        results = MySQLConnection().query_db(query, data)
        peliculas = []
        for row in results:
            peliculas.append(cls(row))
        return peliculas

    @classmethod
    def search_by_year(cls, year):
        """Buscar películas por año de estreno"""
        query = """SELECT p.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM peliculas p 
                   JOIN usuarios u ON p.usuario_id = u.id 
                   WHERE YEAR(p.fecha_estreno) = %(year)s
                   ORDER BY p.created_at DESC;"""
        data = {'year': year}
        results = MySQLConnection().query_db(query, data)
        peliculas = []
        for row in results:
            peliculas.append(cls(row))
        return peliculas

    @classmethod
    def get_stats(cls):
        """Obtener estadísticas de las películas"""
        query = """SELECT 
                   COUNT(*) as total_peliculas,
                   COUNT(DISTINCT usuario_id) as total_usuarios,
                   MIN(fecha_estreno) as pelicula_mas_antigua,
                   MAX(fecha_estreno) as pelicula_mas_reciente
                   FROM peliculas;"""
        result = MySQLConnection().query_db(query)
        return result[0] if result else None