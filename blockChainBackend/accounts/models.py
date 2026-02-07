from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ("admin","Admin"),
        ("university","University"),
        ("verifier","Verifier")
    )
    role = models.CharField(max_length=20,choices=ROLE_CHOICES)
    wallet_address = models.CharField(max_length=42,blank=True,null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
