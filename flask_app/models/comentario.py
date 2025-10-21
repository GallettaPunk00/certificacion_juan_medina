from config.mysqlconnection import connectToMySQL

class Comentario:
    def __init__(self, data):
        self.id = data.get('id')
        self.contenido = data.get('contenido')
        self.usuario_id = data.get('usuario_id')
        self.pelicula_id = data.get('pelicula_id')
        self.created_at = data.get('created_at')
        # Información del usuario que hizo el comentario
        self.usuario_nombre = data.get('usuario_nombre', '')
        self.usuario_apellido = data.get('usuario_apellido', '')

    @classmethod
    def get_by_pelicula_id(cls, pelicula_id):
        query = """SELECT c.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido 
                   FROM comentarios c 
                   JOIN usuarios u ON c.usuario_id = u.id 
                   WHERE c.pelicula_id = %(pelicula_id)s 
                   ORDER BY c.created_at DESC;"""
        data = {'pelicula_id': pelicula_id}
        results = connectToMySQL('cinepedia_db').query_db(query, data)
        comentarios = []
        for row in results:
            comentarios.append(cls(row))
        return comentarios

    @classmethod
    def save(cls, data):
        query = """INSERT INTO comentarios (contenido, usuario_id, pelicula_id) 
                   VALUES (%(contenido)s, %(usuario_id)s, %(pelicula_id)s);"""
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @classmethod
    def delete(cls, id, usuario_id):
        query = "DELETE FROM comentarios WHERE id = %(id)s AND usuario_id = %(usuario_id)s;"
        data = {'id': id, 'usuario_id': usuario_id}
        return connectToMySQL('cinepedia_db').query_db(query, data)

    @classmethod
    def get_by_id(cls, id):
        query = "SELECT * FROM comentarios WHERE id = %(id)s;"
        data = {'id': id}
        result = connectToMySQL('cinepedia_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @staticmethod
    def validate_comentario(data):
        errors = []
        
        # Validar contenido
        if len(data['contenido']) < 3:
            errors.append("El comentario debe tener al menos 3 caracteres")
        
        if len(data['contenido']) > 500:
            errors.append("El comentario no puede exceder los 500 caracteres")
        
        return errors

    @staticmethod
    def can_delete(comentario_id, usuario_id):
        """Verificar si el usuario puede eliminar el comentario"""
        comentario = Comentario.get_by_id(comentario_id)
        if comentario and comentario.usuario_id == usuario_id:
            return True
        return False
