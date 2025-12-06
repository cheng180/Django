from django.db import models

# Create your models here.


class Data(models.Model):
    ti = models.IntegerField(default=1)
    power = models.IntegerField(default=0)