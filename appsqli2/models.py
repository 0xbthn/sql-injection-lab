from django.db import models

# Create your models here.
class Users(models.Model):
    username = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Secret2Flag(models.Model):
    flag = models.CharField(max_length=255)

    def __str__(self):
        return self.flag

