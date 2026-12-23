from django.contrib import admin
from .models import Group, Transaction, Settlement

# Register your models here.
class GroupAdmin(admin.ModelAdmin):
    pass

class TransactionAdmin(admin.ModelAdmin):
    pass

class SettlementAdmin(admin.ModelAdmin):
    pass

admin.site.register(Group, GroupAdmin)
admin.site.register(Transaction, TransactionAdmin)
admin.site.register(Settlement, SettlementAdmin)