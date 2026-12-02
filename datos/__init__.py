"""
Módulo de datos para la gestión de posts, comments, albums, photos,todos y users. 
Contiene funciones para interactuar con la base de datos y realizar operaciones CRUD en las tablas correspondientes.
"""
from datos.conexion import conectar_db
from datos.modelos.address import Address
from datos.modelos.album import Album
from datos.modelos.comment import Comment
from datos.modelos.company import Company
from datos.modelos.geo import Geo
from datos.modelos.photo import Photo
from datos.modelos.post import Post
from datos.modelos.todo import Todo
from datos.modelos.user import User