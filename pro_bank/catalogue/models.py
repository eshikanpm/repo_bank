from django.db import models

class Catalogue(models.Model):
    product_name=models.CharField(max_length=100)
    product_id=models.CharField(max_length=100)
    product_image=models.TextField()
    product_availability=models.TextField()
