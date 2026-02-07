from django.db import models
from django.conf import settings
# Create your models here.


class Certificate(models.Model):
    issuer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    reg_no = models.CharField(max_length=100)
    course = models.CharField(max_length=255)
    year = models.CharField(max_length=10)

    pdf_file = models.FileField(upload_to="certificates/")
    pdf_hash = models.CharField(max_length=66,unique=True)
    meta_hash = models.CharField(max_length=66)
    cert_id = models.CharField(max_length=12,unique=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cert_id
