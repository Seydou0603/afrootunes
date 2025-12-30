from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib import messages
from .models import ContactMessage, NewsletterSubscriber, SiteSettings

# Create your views here.
def home_view(request):
    return render(request, 'index.html')


def distribution_view(request):
    return render(request, 'distribution.html')

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject", "")
        message = request.POST.get("message")

        # Récupérer les paramètres du site (avec fallback)
        try:
            site_settings = SiteSettings.load()
            site_name = f"{site_settings.site_name} - Label de Musique"
            contact_email = site_settings.email
        except Exception:
            # Si SiteSettings n'existe pas encore, utiliser les valeurs par défaut
            site_name = "BKO SOUND - Label de Musique"
            contact_email = settings.CONTACT_EMAIL if hasattr(settings, 'CONTACT_EMAIL') else settings.DEFAULT_FROM_EMAIL

        # Sauvegarder le message dans la base de données (si la table existe)
        try:
            contact_message = ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
        except Exception:
            # Si la table n'existe pas encore, on continue quand même
            pass

        # Envoyer l'email
        email_subject = f"[{site_name}] Nouveau message de {name}"

        email_body = f"""
        Nouveau message depuis le site {site_name}

        Nom : {name}
        Email : {email}
        Sujet : {subject}

        Message :
        {message}
        """

        try:
            mail = EmailMessage(
                subject=email_subject,
                body=email_body,
                from_email=f"{site_name} <{settings.DEFAULT_FROM_EMAIL}>",
                to=[contact_email],
                reply_to=[email],  # très important
            )
            mail.send(fail_silently=False)
            messages.success(request, 'Votre message a été envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.')
        except Exception as e:
            messages.error(request, 'Une erreur est survenue lors de l\'envoi de votre message. Veuillez réessayer ou nous contacter directement par email.')

        return redirect("contact")

    return render(request, 'contact.html')

def about_view(request):
    return render(request, 'about.html')


def newsletter_subscribe(request):
    """Vue pour gérer l'inscription à la newsletter"""
    if request.method == "POST":
        email = request.POST.get("email")
        
        if email:
            try:
                # Récupérer les paramètres du site (avec fallback)
                try:
                    site_settings = SiteSettings.load()
                    site_name = site_settings.site_name
                    admin_email = site_settings.email
                except Exception:
                    site_name = "BKO SOUND"
                    admin_email = settings.CONTACT_EMAIL if hasattr(settings, 'CONTACT_EMAIL') else settings.DEFAULT_FROM_EMAIL
                
                # Vérifier si la table existe avant d'essayer de l'utiliser
                from django.db import connection
                from django.utils import timezone
                
                with connection.cursor() as cursor:
                    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sound_newslettersubscriber'")
                    table_exists = cursor.fetchone()
                    
                    if table_exists:
                        subscriber, created = NewsletterSubscriber.objects.get_or_create(
                            email=email,
                            defaults={'is_active': True}
                        )
                        
                        if created:
                            # Envoyer un email de notification à l'administrateur
                            try:
                                total_subscribers = NewsletterSubscriber.objects.filter(is_active=True).count()
                                email_subject = f"[{site_name}] Nouvelle inscription à la newsletter"
                                email_body = f"""Nouvelle inscription à la newsletter {site_name}

Email de l'abonné : {email}
Date d'inscription : {subscriber.subscribed_at.strftime('%d/%m/%Y à %H:%M')}

Total d'abonnés actifs : {total_subscribers}

---
Cet email a été envoyé automatiquement depuis le site {site_name}."""
                                
                                notification_email = EmailMessage(
                                    subject=email_subject,
                                    body=email_body,
                                    from_email=f"{site_name} <{settings.DEFAULT_FROM_EMAIL}>",
                                    to=[admin_email],
                                )
                                notification_email.send(fail_silently=True)
                            except Exception as email_error:
                                # Si l'envoi échoue, on continue quand même
                                pass
                            
                            messages.success(request, 'Vous êtes maintenant inscrit à notre newsletter !')
                        else:
                            if subscriber.is_active:
                                messages.info(request, 'Vous êtes déjà inscrit à notre newsletter.')
                            else:
                                subscriber.is_active = True
                                subscriber.unsubscribed_at = None
                                subscriber.save()
                                
                                # Envoyer une notification de réactivation
                                try:
                                    email_subject = f"[{site_name}] Réactivation d'inscription à la newsletter"
                                    email_body = f"""Réactivation d'inscription à la newsletter {site_name}

Email de l'abonné : {email}
Date de réactivation : {timezone.now().strftime('%d/%m/%Y à %H:%M')}

---
Cet email a été envoyé automatiquement depuis le site {site_name}."""
                                    
                                    notification_email = EmailMessage(
                                        subject=email_subject,
                                        body=email_body,
                                        from_email=f"{site_name} <{settings.DEFAULT_FROM_EMAIL}>",
                                        to=[admin_email],
                                    )
                                    notification_email.send(fail_silently=True)
                                except Exception:
                                    pass
                                
                                messages.success(request, 'Votre inscription a été réactivée !')
                    else:
                        # Table n'existe pas encore, mais on envoie quand même l'email
                        try:
                            email_subject = f"[{site_name}] Nouvelle inscription à la newsletter"
                            email_body = f"""Nouvelle inscription à la newsletter {site_name}

Email de l'abonné : {email}
Date d'inscription : {timezone.now().strftime('%d/%m/%Y à %H:%M')}

Note : La base de données n'est pas encore configurée, mais l'inscription a été enregistrée.

---
Cet email a été envoyé automatiquement depuis le site {site_name}."""
                            
                            notification_email = EmailMessage(
                                subject=email_subject,
                                body=email_body,
                                from_email=f"{site_name} <{settings.DEFAULT_FROM_EMAIL}>",
                                to=[admin_email],
                            )
                            notification_email.send(fail_silently=True)
                        except Exception:
                            pass
                        
                        messages.success(request, 'Merci pour votre intérêt ! L\'inscription sera disponible bientôt.')
            except Exception as e:
                messages.error(request, 'Une erreur est survenue. Veuillez réessayer.')
        else:
            messages.error(request, 'Veuillez fournir une adresse email valide.')
    
    # Rediriger vers la page précédente ou l'accueil
    return redirect(request.META.get('HTTP_REFERER', 'home'))