# Guide de déploiement sur Render.com

## Configuration requise sur Render

### 1. Variables d'environnement à configurer

Dans le tableau de bord Render, allez dans votre service → Environment et ajoutez ces variables :

#### Obligatoires :
- `SECRET_KEY` : Une clé secrète Django (générez-en une avec `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)
- `DEBUG` : `False` (pour la production)
- `ALLOWED_HOSTS` : Votre domaine Render (ex: `votre-app.onrender.com`) ou plusieurs domaines séparés par des virgules

#### Base de données :
- `DATABASE_URL` : Render fournit automatiquement cette variable si vous créez une base de données PostgreSQL. Sinon, créez une base de données PostgreSQL dans Render et la variable sera automatiquement configurée.

#### Optionnelles (Email) :
- `EMAIL_HOST` : Serveur SMTP (par défaut: `smtp.gmail.com`)
- `EMAIL_PORT` : Port SMTP (par défaut: `587`)
- `EMAIL_HOST_USER` : Votre email
- `EMAIL_HOST_PASSWORD` : Mot de passe de l'application
- `EMAIL_USE_TLS` : `True` (par défaut)

### 2. Configuration du service sur Render

1. **Type de service** : Web Service
2. **Build Command** : `pip install -r requirements.txt && python manage.py collectstatic --noinput`
3. **Start Command** : `gunicorn label.wsgi --log-file -`
   - Ou utilisez le Procfile (Render le détectera automatiquement)

### 3. Base de données PostgreSQL

1. Créez une nouvelle base de données PostgreSQL dans Render
2. Render configurera automatiquement la variable `DATABASE_URL`
3. Les migrations seront exécutées automatiquement lors du build si vous utilisez `build.sh`

### 4. Fichiers statiques

Les fichiers statiques sont gérés par WhiteNoise. Ils seront collectés automatiquement lors du build.

### 5. Fichiers média

⚠️ **Important** : Les fichiers uploadés (médias) ne sont pas persistants sur Render par défaut. Pour les fichiers média :
- Utilisez un service de stockage cloud (AWS S3, Cloudinary, etc.)
- Ou configurez un volume persistant sur Render (service payant)

### 6. Commandes utiles

Après le déploiement, vous pouvez exécuter des commandes Django via le shell Render :
- Créer un superutilisateur : `python manage.py createsuperuser`
- Vérifier la configuration : `python manage.py check --deploy`

## Checklist de déploiement

- [ ] Variables d'environnement configurées (SECRET_KEY, DEBUG, ALLOWED_HOSTS)
- [ ] Base de données PostgreSQL créée sur Render
- [ ] Build command configuré
- [ ] Start command configuré (ou Procfile présent)
- [ ] Fichiers statiques collectés (automatique avec build.sh)
- [ ] Migrations exécutées (automatique avec build.sh)
- [ ] Superutilisateur créé (via shell Render)

## Dépannage

### Erreur : "DisallowedHost"
→ Vérifiez que `ALLOWED_HOSTS` contient votre domaine Render

### Erreur : "SECRET_KEY not set"
→ Vérifiez que la variable d'environnement `SECRET_KEY` est configurée (avec underscore, pas de tiret)

### Erreur : "No module named 'whitenoise'"
→ Vérifiez que `requirements.txt` contient `whitenoise==6.7.0`

### Erreur de base de données
→ Vérifiez que `DATABASE_URL` est configuré (automatique si vous avez créé une base PostgreSQL)

