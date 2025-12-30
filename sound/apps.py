from django.apps import AppConfig


class SoundConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sound'
    
    def ready(self):
        """Charger l'admin lors du démarrage de l'application"""
        try:
            import sound.admin  # Force le chargement de l'admin
        except Exception:
            # Si l'admin ne peut pas être chargé (migrations non appliquées), ignorer
            pass