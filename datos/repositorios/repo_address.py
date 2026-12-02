from datos.modelos.address import Address
from auxiliares import mensaje_error


def listado_addresses():
    try:
        direcciones = Address.select()
        if direcciones:
            return direcciones
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_address_id(id_direccion):
    try:
        direccion = Address.get_by_id(id_direccion)
        if direccion:
            return direccion
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_address(direccion: Address):
    try:
        respuesta = direccion.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito, ID: {direccion.id}')
    except Exception as error:
        print(f'{mensaje_error}{error}')
