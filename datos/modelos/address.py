from peewee import Model, AutoField, CharField, ForeignKeyField
from modelos.geo import Geo
from datos.conexion import conectar_db
database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class Address(BaseModel):
    id = AutoField()
    street = CharField(max_length=50, null=False)
    suite = CharField(max_length=20, null=False)
    city = CharField(max_length=50, null=False)
    zipcode = CharField(max_length=20, null=False)
    geo = ForeignKeyField(Geo, backref='addresses',
                          on_delete='RESTRICT', null=False)

    class Meta:
        table_name = 'addresses'
