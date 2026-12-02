from peewee import Model, AutoField
from datos.conexion import conectar_db
database = conectar_db()


class BaseModel(Model):
    class Meta:
        database = database


class Comment(BaseModel):
    id = AutoField()

    class Meta:
        table_name = 'comments'