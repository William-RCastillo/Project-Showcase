from django.apps import AppConfig


class PersonasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'personas'

class DomiciliosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'domicilios'
