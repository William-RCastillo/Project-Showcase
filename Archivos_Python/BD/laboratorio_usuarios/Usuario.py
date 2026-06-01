from logger_base import log

class Persona:
    def __init__(self, id_persona=None, usuario=None, password=None):
        self._id_persona = id_persona
        self._usuario = usuario
        self._password = password

    def __str__(self):
        return f'''
            Id Persona: {self._id_persona}, Usuario: {self._usuario},
            Password: {self._password}
'''

    @property
    def id_persona(self):
        return self.id_persona

    @id_persona.setter
    def id_persona(self, id_persona):
        self._id_persona = id_persona


    @property
    def usuario(self):
        return self._usuario


    @usuario.setter
    def usuario(self, usuario):
        self._usuario = usuario


    @property
    def password(self):
        return self._password


    @password.setter
    def password(self, password):
        self._password = password




