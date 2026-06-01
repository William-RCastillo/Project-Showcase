import sys

import UsuarioDao
from cursor_del_pool import CursorDelPool
from Usuario import Persona
from UsuarioDao import PersonaDAO
from logger_base import log

print('bienvenido')

while True:
    print(f'''Menu de opciones:'
          1) Lista de usuarios
          2) Agregar usuarios
          3) Actualizar usuario
          4) Eliminar usuario
          5) Salir''')
    menu = int(input('elige una opcion: '))

    if menu == 1:
        PersonaDAO.seleccionar()
    elif menu == 2:
        nombre = input("indique su usuario")
        clave = input("digite su clave")
        persona = Persona(usuario=nombre,password=clave)
        PersonaDAO.insertar(persona)
    elif menu == 3:
        id_modificar= input("indique su id a modificar")
        nombre = input("indique su nuevo usuario")
        clave = input("digite su nueva clave")
        persona = Persona(id_persona=id_modificar,usuario=nombre, password=clave)
        PersonaDAO.actualizar(persona)
    elif menu == 4:
        id_eliminar= int(input("indique su id a eliminar"))
        Persona(id_persona=id_eliminar)
        PersonaDAO.actualizar(Persona)
    elif menu == 5:
        sys.exit()
    else:
        log.error('opcion invalida')

