from peewee import Model, AutoField, CharField, TextField
from datos.conexion import conectar_db
database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class Company(BaseModel):
    id = AutoField()
    name = CharField(max_length=50, null=False)
    catchPhrase = TextField(null=False)
    bs = CharField(max_length=255, null=False)

    class Meta:
        table_name = 'companies'
