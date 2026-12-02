from peewee import Model, AutoField, DecimalField
from datos.conexion import conectar_db
database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class Geo(BaseModel):
    id = AutoField()
    lat = DecimalField(max_digits=8, decimal_places=4, null=False)
    lng = DecimalField(max_digits=8, decimal_places=4, null=False)

    class Meta:
        table_name = 'geos'
