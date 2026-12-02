from datos.modelos.geo import Geo
from auxiliares import mensaje_error


def listado_geos():
    try:
        geolocalizaciones = Geo.select()
        if geolocalizaciones:
            return geolocalizaciones
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_geo_id(id_geo):
    try:
        geolocalizacion = Geo.get_by_id(id_geo)
        if geolocalizacion:
            return geolocalizacion
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_geo(geolocalizacion: Geo):
    try:
        respuesta = geolocalizacion.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito, ID: {geolocalizacion.id}')
    except Exception as error:
        print(f'{mensaje_error}{error}')
