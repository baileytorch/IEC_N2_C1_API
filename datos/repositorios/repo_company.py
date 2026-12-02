from datos.modelos.company import Company
from auxiliares import mensaje_error


def listado_companies():
    try:
        empresas = Company.select()
        if empresas:
            return empresas
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_company_id(id_company):
    try:
        empresa = Company.get_by_id(id_company)
        if empresa:
            return empresa
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_company_name(nombre_empresa):
    try:
        empresa = Company.select().where(Company.name == nombre_empresa).first()
        if empresa:
            return empresa
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_company(empresa: Company):
    try:
        respuesta = empresa.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito, ID: {empresa.id}')
    except Exception as error:
        print(f'{mensaje_error}{error}')
