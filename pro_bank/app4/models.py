from django.db import models

class Bank(models.Model):
    acc_holder=models.CharField(max_length=200)
    acc_number=models.IntegerField()
    ifsc_code=models.CharField(max_length=200)
    address=models.TextField()
