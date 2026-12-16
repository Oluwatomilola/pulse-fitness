from django.db import models

# Create your models here.
class GymClass(models.Model):
    name = models.CharField(max_length=100)
    day = models.CharField(max_length=20)
    spots = models.IntegerField()

    def __str__(self):
        return self.name

class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name    

