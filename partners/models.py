from django.db import models
from django.contrib.auth.models import AbstractUser

# --------------------------------------------------
# PARTNER MODEL
# --------------------------------------------------
class Partner(AbstractUser):
    investment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=75000)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = 'Partner'
        verbose_name_plural = 'Partners'
        ordering = ['first_name', 'last_name']