from conexion import Conexion
from cursor_del_pool import CursorDelPool
from Usuario import Persona
from logger_base import log

class PersonaDAO:
    _SELECCIONAR = 'SELECT * FROM users ORDER BY id_usuario'
    _INSERTAR ='INSERT INTO users(usuario, pass) VALUES(%s, %s)'
    _ACTUALIZAR ='UPDATE users SET usuario=%s, pass=%s WHERE id_usuario=%s'
    _ELIMINAR = 'DELETE FROM users WHERE id_usuario=%s'

    @classmethod
    def seleccionar(cls):
        with CursorDelPool() as cursor:
            cursor.execute(cls._SELECCIONAR)
            registros =cursor.fetchall()

            for registro in registros:
                persona = Persona(registro[0], registro[1], registro[2])
                print(persona)

    @classmethod
    def insertar(cls, persona):
        with CursorDelPool() as cursor:
            valores = (persona.usuario, persona.password)
            cursor.execute(cls._INSERTAR, valores)
            log.debug(f'Persona insertada: {persona}')
            return cursor.rowcount

    @classmethod
    def actualizar(cls,persona):
        with CursorDelPool() as cursor:
            valores = (persona.usuario,persona.password, persona.id_persona)
            cursor.execute(cls._ACTUALIZAR, valores)
            log.debug(f'Objeto modificado: {persona}')
            return cursor.rowcount

    @classmethod
    def eliminar(cls, persona):
        with CursorDelPool() as cursor:
            valores = (persona.id_usuario,)
            cursor.execute(cls._ELIMINAR, valores)
            log.debug(f'Objeto eliminado: {persona}')
            return cursor.rowcount

#if __name__ == '__main__':

