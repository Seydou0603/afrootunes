from django.db import models
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError

# Create your models here.

class SiteSettings(models.Model):
    """Modèle singleton pour les paramètres généraux du site"""
    site_name = models.CharField(max_length=200, default="BKO SOUND", verbose_name="Nom du site")
    site_tagline = models.CharField(max_length=200, default="Découvrez la musique de demain", verbose_name="Slogan")
    
    # Informations de contact
    address = models.CharField(max_length=500, default="Bamako, Mali", verbose_name="Adresse")
    phone = models.CharField(max_length=20, default="+223 79601646", verbose_name="Téléphone")
    email = models.EmailField(default="Seydoucheickml@gmail.com", verbose_name="Email de contact")
    working_hours = models.TextField(
        default="Lun - Ven : 9h00 - 18h00\nSam - Dim : Fermé",
        verbose_name="Horaires d'ouverture"
    )
    
    class Meta:
        verbose_name = "Paramètres du site"
        verbose_name_plural = "Paramètres du site"
    
    def save(self, *args, **kwargs):
        # S'assurer qu'il n'y a qu'une seule instance
        self.pk = 1
        super().save(*args, **kwargs)
    
    def __str__(self):
        return "Paramètres du site"
    
    @classmethod
    def load(cls):
        """Méthode pour charger ou créer l'instance unique"""
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


class SocialLink(models.Model):
    """Modèle pour les liens des réseaux sociaux"""
    PLATFORM_CHOICES = [
        ('facebook', 'Facebook'),
        ('instagram', 'Instagram'),
        ('tiktok', 'TikTok'),
        ('youtube', 'YouTube'),
        ('twitter', 'Twitter'),
        ('linkedin', 'LinkedIn'),
    ]
    
    platform = models.CharField(
        max_length=20,
        choices=PLATFORM_CHOICES,
        unique=True,
        verbose_name="Plateforme"
    )
    url = models.URLField(verbose_name="URL")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    
    class Meta:
        verbose_name = "Lien social"
        verbose_name_plural = "Liens sociaux"
        ordering = ['order', 'platform']
    
    def __str__(self):
        return f"{self.get_platform_display()} - {self.url}"


class ContactMessage(models.Model):
    """Modèle pour stocker les messages de contact"""
    name = models.CharField(max_length=200, verbose_name="Nom")
    email = models.EmailField(verbose_name="Email")
    subject = models.CharField(max_length=200, blank=True, null=True, verbose_name="Sujet")
    message = models.TextField(verbose_name="Message")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de réception")
    is_read = models.BooleanField(default=False, verbose_name="Lu")
    is_archived = models.BooleanField(default=False, verbose_name="Archivé")
    
    class Meta:
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Message de {self.name} - {self.created_at.strftime('%d/%m/%Y %H:%M')}"


class NewsletterSubscriber(models.Model):
    """Modèle pour les abonnés à la newsletter"""
    email = models.EmailField(unique=True, verbose_name="Email")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'inscription")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    unsubscribed_at = models.DateTimeField(null=True, blank=True, verbose_name="Date de désinscription")
    
    class Meta:
        verbose_name = "Abonné newsletter"
        verbose_name_plural = "Abonnés newsletter"
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email


class TeamMember(models.Model):
    """Modèle pour les membres de l'équipe"""
    name = models.CharField(max_length=200, verbose_name="Nom")
    position = models.CharField(max_length=200, verbose_name="Poste")
    bio = models.TextField(verbose_name="Biographie")
    photo = models.ImageField(upload_to='team/', blank=True, null=True, verbose_name="Photo")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    
    class Meta:
        verbose_name = "Membre de l'équipe"
        verbose_name_plural = "Membres de l'équipe"
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.position}"
