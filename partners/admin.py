from django.contrib import admin
from partners.models import Partner

# --------------------------------------------------
# PARTNER ADMIN
# --------------------------------------------------
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'designation', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('first_name', 'last_name', 'email', 'designation')
    ordering = ('first_name', 'last_name')

admin.site.register(Partner, PartnerAdmin)