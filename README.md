# AFRO TUNES - Site Web du Label Musical

Site vitrine du label de distribution musicale AFRO TUNES.

## 🚀 Installation Rapide

### Développement Local

1. **Cloner le projet**
```bash
git clone <votre-repo>
cd BACKEND
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer l'environnement**
```bash
cp .env.example .env
# Éditez .env avec vos paramètres
```

5. **Appliquer les migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Créer un superutilisateur**
```bash
python manage.py createsuperuser
```

7. **Lancer le serveur de développement**
```bash
python manage.py runserver
```

Le site sera accessible sur `http://127.0.0.1:8000`

## 📋 Fonctionnalités

- ✅ Site vitrine responsive
- ✅ Formulaire de contact avec notifications email
- ✅ Newsletter avec gestion des abonnés
- ✅ Administration Django complète
- ✅ Gestion des liens sociaux
- ✅ Gestion des paramètres du site
- ✅ Gestion des membres de l'équipe avec photos
- ✅ Images de fond élégantes sur les sections hero

## 🔧 Configuration

### Variables d'environnement (.env)

Copiez `.env.example` vers `.env` et configurez :

- `SECRET_KEY` : Clé secrète Django (générez-en une nouvelle pour la production)
- `DEBUG` : `True` pour développement, `False` pour production
- `ALLOWED_HOSTS` : Domaines autorisés (séparés par des virgules)
- Configuration email (SMTP)

### Administration

Accédez à l'admin sur `/admin/` pour :
- Configurer les paramètres du site
- Gérer les liens sociaux
- Voir les messages de contact
- Gérer les abonnés à la newsletter
- Gérer les membres de l'équipe

## 🚢 Déploiement

Consultez `DEPLOYMENT.md` pour un guide complet de déploiement.

### Commandes rapides

```bash
# Préparer pour la production
python manage_production.py

# Collecter les fichiers statiques
python manage.py collectstatic

# Vérifier la configuration
python manage.py check --deploy
```

## 📁 Structure du Projet

```
BACKEND/
├── label/              # Configuration du projet Django
├── sound/              # Application principale
│   ├── models.py       # Modèles de données
│   ├── views.py        # Vues
│   ├── admin.py        # Configuration admin
│   ├── templates/      # Templates HTML
│   └── static/         # Fichiers statiques (CSS, JS)
├── media/              # Fichiers uploadés (logos, photos)
├── requirements.txt    # Dépendances Python
├── .env.example        # Exemple de configuration
└── manage.py          # Script de gestion Django
```

## 🔒 Sécurité

- ⚠️ **IMPORTANT** : Ne commitez jamais le fichier `.env` dans Git
- Changez la `SECRET_KEY` en production
- Mettez `DEBUG=False` en production
- Configurez `ALLOWED_HOSTS` avec votre domaine
- Activez HTTPS/SSL en production

## 📞 Support

Pour toute question ou problème, contactez l'équipe de développement.

## 📄 Licence

Tous droits réservés © 2025 AFRO TUNES

