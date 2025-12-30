from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import SiteSettings, SocialLink, ContactMessage, NewsletterSubscriber, TeamMember


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Admin pour les paramètres du site"""
    
    def has_add_permission(self, request):
        # Empêcher l'ajout de plusieurs instances
        try:
            return not SiteSettings.objects.exists()
        except Exception:
            # Si la table n'existe pas encore, permettre l'ajout
            return True
    
    def has_delete_permission(self, request, obj=None):
        # Empêcher la suppression
        return False
    
    def has_change_permission(self, request, obj=None):
        # Toujours permettre la modification
        return True
    
    def has_view_permission(self, request, obj=None):
        # Toujours permettre la visualisation
        return True
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('site_name', 'site_tagline')
        }),
        ('Informations de contact', {
            'fields': ('address', 'phone', 'email', 'working_hours')
        }),
    )
    
    list_display = ('site_name', 'email', 'phone')
    
    def get_readonly_fields(self, request, obj=None):
        # Aucun champ en lecture seule
        return []
    
    def changelist_view(self, request, extra_context=None):
        # Vérifier d'abord si la table existe
        try:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sound_sitesettings'")
                if not cursor.fetchone():
                    # Table n'existe pas, afficher la liste normale (vide)
                    return super().changelist_view(request, extra_context)
        except Exception:
            # En cas d'erreur, afficher la liste normale
            return super().changelist_view(request, extra_context)
        
        # Rediriger vers l'édition de l'instance unique
        try:
            obj = SiteSettings.load()
            if obj and obj.pk:
                return admin.ModelAdmin.changeform_view(self, request, object_id=str(obj.pk), extra_context=extra_context)
        except (SiteSettings.DoesNotExist, Exception):
            pass
        
        # Si l'objet n'existe pas encore, créer une nouvelle instance
        try:
            obj = SiteSettings.objects.create(pk=1)
            return admin.ModelAdmin.changeform_view(self, request, object_id=str(obj.pk), extra_context=extra_context)
        except Exception:
            # Si la création échoue, afficher la liste normale
            return super().changelist_view(request, extra_context)


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    """Admin pour les liens sociaux"""
    list_display = ('platform', 'url', 'is_active', 'order', 'preview_link')
    list_editable = ('is_active', 'order')
    list_filter = ('is_active', 'platform')
    search_fields = ('platform', 'url')
    list_per_page = 25
    
    fields = ('platform', 'url', 'is_active', 'order')
    
    def preview_link(self, obj):
        if obj and obj.url:
            return format_html(
                '<a href="{}" target="_blank" rel="noopener noreferrer">Voir le lien</a>',
                obj.url
            )
        return "-"
    preview_link.short_description = "Aperçu"
    
    def has_add_permission(self, request):
        return True
    
    def has_change_permission(self, request, obj=None):
        return True
    
    def has_delete_permission(self, request, obj=None):
        return True


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin pour les messages de contact"""
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read', 'is_archived', 'view_message')
    list_filter = ('is_read', 'is_archived', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    date_hierarchy = 'created_at'
    list_per_page = 25
    list_select_related = True
    
    fieldsets = (
        ('Informations', {
            'fields': ('name', 'email', 'subject', 'created_at')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Statut', {
            'fields': ('is_read', 'is_archived')
        }),
    )
    
    actions = ['mark_as_read', 'mark_as_unread', 'archive_messages', 'unarchive_messages']
    
    def view_message(self, obj):
        if obj and obj.pk:
            try:
                url = reverse('admin:sound_contactmessage_change', args=[obj.pk])
                return format_html(
                    '<a href="{}" class="button">Voir</a>',
                    url
                )
            except Exception:
                return "-"
        return "-"
    view_message.short_description = "Action"
    view_message.allow_tags = True
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
        self.message_user(request, f"{queryset.count()} message(s) marqué(s) comme lu(s).")
    mark_as_read.short_description = "Marquer comme lu"
    
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
        self.message_user(request, f"{queryset.count()} message(s) marqué(s) comme non lu(s).")
    mark_as_unread.short_description = "Marquer comme non lu"
    
    def archive_messages(self, request, queryset):
        queryset.update(is_archived=True)
        self.message_user(request, f"{queryset.count()} message(s) archivé(s).")
    archive_messages.short_description = "Archiver les messages sélectionnés"
    
    def unarchive_messages(self, request, queryset):
        queryset.update(is_archived=False)
        self.message_user(request, f"{queryset.count()} message(s) désarchivé(s).")
    unarchive_messages.short_description = "Désarchiver les messages sélectionnés"
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        # Par défaut, ne pas afficher les messages archivés
        if request.GET.get('archived') != '1':
            return qs.filter(is_archived=False)
        return qs


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    """Admin pour les abonnés à la newsletter"""
    list_display = ('email', 'subscribed_at', 'is_active', 'unsubscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)
    readonly_fields = ('subscribed_at',)
    date_hierarchy = 'subscribed_at'
    list_per_page = 25
    
    fieldsets = (
        ('Informations', {
            'fields': ('email', 'subscribed_at', 'is_active', 'unsubscribed_at')
        }),
    )
    
    actions = ['activate_subscribers', 'deactivate_subscribers', 'export_emails']
    
    def activate_subscribers(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f"{queryset.count()} abonné(s) activé(s).")
    activate_subscribers.short_description = "Activer les abonnés sélectionnés"
    
    def deactivate_subscribers(self, request, queryset):
        from django.utils import timezone
        queryset.update(is_active=False, unsubscribed_at=timezone.now())
        self.message_user(request, f"{queryset.count()} abonné(s) désactivé(s).")
    deactivate_subscribers.short_description = "Désactiver les abonnés sélectionnés"
    
    def export_emails(self, request, queryset):
        """Exporter les emails des abonnés actifs"""
        import csv
        from django.http import HttpResponse
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="newsletter_subscribers.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Email', 'Date d\'inscription', 'Actif'])
        
        for subscriber in queryset.filter(is_active=True):
            writer.writerow([subscriber.email, subscriber.subscribed_at, subscriber.is_active])
        
        return response
    export_emails.short_description = "Exporter les emails (CSV)"
