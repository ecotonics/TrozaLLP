from django.contrib import admin
from investment.models import Expense, Investment

# --------------------------------------------------
# INVESTMENT ADMIN
# --------------------------------------------------
class InvestmentAdmin(admin.ModelAdmin):
    list_display = ('partner', 'amount', 'date', 'description')
    list_filter = ('date',)
    search_fields = ('partner__first_name', 'partner__last_name', 'description')
    ordering = ('-date',)

admin.site.register(Investment, InvestmentAdmin)

# --------------------------------------------------
# EXPENSE ADMIN
# --------------------------------------------------
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('amount', 'date', 'description')
    list_filter = ('date',)
    search_fields = ('description',)
    ordering = ('-date',)

admin.site.register(Expense, ExpenseAdmin)