from django.contrib import admin
from .models import AppUser, Session, Secret, Group, Transaction

class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'name', 'email', 'superuser', 'created_at', 'updated_at')
    search_fields = ('name', 'email', 'user_id')
    list_filter = ('superuser', 'created_at', 'updated_at')

class SessionAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'started_at', 'expires_at')

class SecretAdmin(admin.ModelAdmin):
    pass

class GroupAdmin(admin.ModelAdmin):
    pass

class TransactionAdmin(admin.ModelAdmin):
    pass

# Register your models here.
admin.site.register(AppUser, UserAdmin)
admin.site.register(Session, SessionAdmin)
admin.site.register(Secret, SecretAdmin)
admin.site.register(Group, GroupAdmin)
admin.site.register(Transaction, TransactionAdmin)