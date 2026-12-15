from django.apps import AppConfig

class PvConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'PV'
    def ready(self):
        from . import signals