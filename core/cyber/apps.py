from django.apps import AppConfig



class CyberConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cyber'
    
    def ready(self):
        import cyber.signals
