from django.db import models
from partners.models import Partner

# --------------------------------------------------
# INVESTMENT MODEL
# --------------------------------------------------
class Investment(models.Model):
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Investment of {self.amount} by {self.partner.get_full_name()} on {self.date}"

# --------------------------------------------------
# EXPENSE MODEL
# --------------------------------------------------
class Expense(models.Model):
    category = models.CharField(max_length=100, choices=[
        ('rent', 'Office'),
        ('marketing', 'Marketing'),
        ('equipment', 'Equipment'),
        ('utilities', 'Utilities'),
        ('travel', 'Travel'),
        ('other', 'Other'),
    ], default='other')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Expense of {self.amount} on {self.date}"