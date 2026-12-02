from peewee import Model, AutoField, CharField, ForeignKeyField
from datos.conexion import conectar_db
from modelos.address import Address
from modelos.company import Company

database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=50, null=False)
    username = CharField(max_length=25, null=False)
    email = CharField(max_length=255, null=False)
    address = ForeignKeyField(Address, backref='users',
                              on_delete='RESTRICT', null=False)
    phone = CharField(max_length=15, null=False)
    website = CharField(max_length=255, null=False)
    company = ForeignKeyField(Company, backref='users',
                              on_delete='RESTRICT', null=False)

    class Meta:
        table_name = 'users'
