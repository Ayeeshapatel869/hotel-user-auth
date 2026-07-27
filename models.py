
# myapp/models.py
from django.db import models
from django.contrib.auth.models import User


class hotelDetails(models.Model):
    # Link each hotel to the user who created it
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='hotels',
        blank=True, null=True
    )
    name = models.CharField(max_length=150, blank=True, null=True)
    address = models.CharField(max_length=150, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name or ''