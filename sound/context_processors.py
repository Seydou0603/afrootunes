from .models import SiteSettings, SocialLink


def get_fa_icon(platform):
    """Retourne la classe FontAwesome appropriée pour chaque plateforme"""
    icon_map = {
        'facebook': 'fa-facebook',
        'instagram': 'fa-instagram',
        'tiktok': 'fa-tiktok',
        'youtube': 'fa-youtube',
        'twitter': 'fa-twitter',
        'linkedin': 'fa-linkedin',
    }
    return icon_map.get(platform, 'fa-link')


def site_settings(request):
    """Context processor pour passer les paramètres du site à tous les templates"""
    # Ne pas exécuter sur les pages admin pour éviter les erreurs
    if request.path.startswith('/admin/'):
        return {
            'site_settings': None,
            'social_links': [],
        }
    
    try:
        # Vérifier si la table existe avant d'essayer de charger
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sound_sitesettings'")
            if cursor.fetchone():
                settings = SiteSettings.load()
            else:
                settings = None
    except Exception:
        settings = None
    
    try:
        # Vérifier si la table existe avant d'essayer de charger
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sound_sociallink'")
            if cursor.fetchone():
                social_links = SocialLink.objects.filter(is_active=True).order_by('order', 'platform')
                # Ajouter l'icône FontAwesome à chaque lien
                for link in social_links:
                    link.fa_icon = get_fa_icon(link.platform)
            else:
                social_links = []
    except Exception:
        social_links = []
    
    return {
        'site_settings': settings,
        'social_links': social_links,
    }

