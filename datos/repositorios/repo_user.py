from datos.modelos.user import User
from auxiliares import mensaje_error


def listado_users():
    try:
        usuarios = User.select()
        if usuarios:
            return usuarios
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_user_id(id_usuario):
    try:
        usuario = User.get_by_id(id_usuario)
        if usuario:
            return usuario
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_user_correo(correo_usuario):
    try:
        usuario = User.select().where(User.email == correo_usuario).first()
        if usuario:
            return usuario
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_user(usuario: User):
    try:
        respuesta = usuario.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito, ID: {usuario.id}')
    except Exception as error:
        print(f'{mensaje_error}{error}')
