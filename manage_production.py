#!/usr/bin/env python
"""
Script pour préparer le site pour la production
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'label.settings')
django.setup()

from django.core.management import call_command
from django.conf import settings

def prepare_production():
    """Préparer le site pour la production"""
    print("=" * 60)
    print("PRÉPARATION POUR LA PRODUCTION")
    print("=" * 60)
    
    # Vérifications
    print("\n1. Vérification de la configuration...")
    if settings.DEBUG:
        print("   ⚠️  ATTENTION: DEBUG est activé!")
        print("   → Mettez DEBUG=False dans votre fichier .env pour la production")
    else:
        print("   ✓ DEBUG est désactivé")
    
    if not settings.ALLOWED_HOSTS:
        print("   ⚠️  ATTENTION: ALLOWED_HOSTS est vide!")
        print("   → Configurez ALLOWED_HOSTS dans votre fichier .env")
    else:
        print(f"   ✓ ALLOWED_HOSTS configuré: {settings.ALLOWED_HOSTS}")
    
    # Collecter les fichiers statiques
    print("\n2. Collecte des fichiers statiques...")
    try:
        call_command('collectstatic', '--noinput', verbosity=0)
        print("   ✓ Fichiers statiques collectés")
    except Exception as e:
        print(f"   ✗ Erreur: {e}")
    
    # Vérifier les migrations
    print("\n3. Vérification des migrations...")
    try:
        call_command('check', '--deploy', verbosity=0)
        print("   ✓ Configuration vérifiée")
    except Exception as e:
        print(f"   ⚠️  Avertissements: {e}")
    
    print("\n" + "=" * 60)
    print("PRÉPARATION TERMINÉE")
    print("=" * 60)
    print("\nProchaines étapes:")
    print("1. Configurez votre serveur web (Nginx/Apache)")
    print("2. Configurez Gunicorn ou uWSGI")
    print("3. Configurez votre base de données (PostgreSQL recommandé)")
    print("4. Activez HTTPS/SSL")
    print("5. Configurez les sauvegardes automatiques")
    print("\nConsultez DEPLOYMENT.md pour plus de détails.")

if __name__ == '__main__':
    prepare_production()

