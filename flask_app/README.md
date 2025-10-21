# 🎬 CinePedia - Sistema CRUD de Películas

Un sistema completo de gestión de películas desarrollado con Flask, MySQL y el patrón MVC.

## 🚀 Características

- **Autenticación completa**: Registro e inicio de sesión con bcrypt
- **CRUD de películas**: Crear, leer, actualizar y eliminar películas
- **Sistema de comentarios**: Los usuarios pueden comentar películas de otros
- **Búsqueda y filtros**: Buscar por nombre, director y año de estreno
- **Estadísticas**: Dashboard con estadísticas del sistema
- **Diseño responsivo**: CSS personalizado sin frameworks
- **Validaciones**: Tanto del lado del servidor como del cliente

## 📋 Requisitos Previos

- Python 3.8+
- MySQL Server
- MySQL Workbench (recomendado)

## 🛠️ Instalación

### 1. Clonar el repositorio
```bash
git clone <tu-repositorio>
cd certificacion_cine_jd2.0/flask_app
```

### 2. Crear entorno virtual
```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requeriments.txt
```

### 4. Configurar MySQL

#### Crear la base de datos:
1. Abre MySQL Workbench
2. Conecta a tu servidor MySQL
3. Ejecuta el script `scripts.sql` que está en la raíz del proyecto
4. Verifica que se creó la base de datos `cinepedia_db`

#### Configurar la conexión:
Edita el archivo `config/mysqlconnection.py` y ajusta los parámetros de conexión:

```python
connection = pymysql.connect(host='localhost',
                           user='root',           # Tu usuario de MySQL
                           password='admin',      # Tu contraseña de MySQL
                           db='cinepedia_db',     # Nombre de la base de datos
                           charset='utf8mb4',
                           cursorclass=pymysql.cursors.DictCursor,
                           autocommit=True)
```

### 5. Ejecutar la aplicación
```bash
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

## 🗂️ Estructura del Proyecto

```
flask_app/
├── app.py                 # Punto de entrada de la aplicación
├── config/
│   └── mysqlconnection.py # Configuración de la base de datos
├── controllers/
│   ├── usuarios.py        # Controlador de usuarios
│   └── pelis.py          # Controlador de películas
├── models/
│   ├── usuario.py        # Modelo de usuario
│   ├── peli.py           # Modelo de película
│   └── comentario.py     # Modelo de comentario
├── templates/
│   ├── base.html         # Plantilla base
│   ├── login.html        # Página de inicio de sesión
│   ├── register.html     # Página de registro
│   ├── dashboard.html    # Dashboard principal
│   ├── crear_peli.html  # Crear película
│   ├── editar_peli.html  # Editar película
│   ├── ver_peli.html     # Ver película
│   └── estadisticas.html # Página de estadísticas
├── static/
│   └── style.css         # Estilos CSS personalizados
├── scripts.sql          # Script de creación de la base de datos
└── requeriments.txt     # Dependencias del proyecto
```

## 🎯 Funcionalidades Implementadas

### Autenticación
- ✅ Registro de usuarios con validaciones
- ✅ Inicio de sesión seguro
- ✅ Cierre de sesión
- ✅ Encriptación de contraseñas con bcrypt

### Gestión de Películas
- ✅ Crear nueva película
- ✅ Ver todas las películas
- ✅ Ver detalles de una película
- ✅ Editar película (solo el autor)
- ✅ Eliminar película (solo el autor)
- ✅ Validaciones de permisos

### Sistema de Comentarios
- ✅ Agregar comentarios a películas
- ✅ Ver comentarios de una película
- ✅ Eliminar comentarios (solo el autor)
- ✅ No permitir comentarios en propias películas

### Búsqueda y Filtros
- ✅ Búsqueda por nombre de película
- ✅ Búsqueda por director
- ✅ Filtro por año de estreno
- ✅ Combinación de filtros

### Estadísticas (Bonus)
- ✅ Total de películas en el sistema
- ✅ Total de usuarios activos
- ✅ Película más antigua
- ✅ Película más reciente
- ✅ Mis películas personales

### Validaciones
- ✅ Validaciones del servidor (Python)
- ✅ Validaciones del cliente (JavaScript)
- ✅ Validación de permisos
- ✅ Validación de datos de entrada

## 🎨 Diseño

- **CSS personalizado** sin frameworks
- **Diseño responsivo** para móviles y desktop
- **Gradientes y efectos modernos**
- **Animaciones suaves**
- **Paleta de colores profesional**

## 🔧 Configuración Adicional

### Cambiar la clave secreta
En `app.py`, cambia la línea:
```python
app.secret_key = 'tu_clave_secreta_muy_segura_aqui_2024'
```

### Configurar para producción
1. Cambiar `debug=True` a `debug=False` en `app.py`
2. Usar variables de entorno para la configuración de la base de datos
3. Configurar un servidor web como Gunicorn

## 🐛 Solución de Problemas

### Error de conexión a MySQL
- Verifica que MySQL esté ejecutándose
- Revisa los parámetros de conexión en `mysqlconnection.py`
- Asegúrate de que la base de datos `cinepedia_db` existe

### Error de módulos no encontrados
- Asegúrate de que el entorno virtual esté activado
- Ejecuta `pip install -r requeriments.txt`

### Error de permisos
- Verifica que el usuario de MySQL tenga permisos para crear bases de datos
- Ejecuta el script `scripts.sql` manualmente en MySQL Workbench

## 📝 Notas de Desarrollo

- El proyecto sigue el patrón **MVC** (Modelo-Vista-Controlador)
- Las contraseñas se encriptan con **bcrypt**
- Se implementan **validaciones** tanto del lado del servidor como del cliente
- El diseño es **completamente personalizable** con CSS
- Se incluyen **funcionalidades bonus** como estadísticas y búsqueda avanzada

## 🚀 Próximos Pasos

Para personalizar el proyecto:
1. Modifica `static/style.css` para cambiar los estilos
2. Ajusta las validaciones en los modelos según tus necesidades
3. Agrega nuevas funcionalidades en los controladores
4. Personaliza las plantillas HTML

¡Disfruta desarrollando con CinePedia! 🎬
