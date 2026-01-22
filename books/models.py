from django.db import models

# Create your models here.
class AddBook(models.Model):
    title = models.CharField(max_length=20)
    author = models.CharField(max_length=20)
    price = models.IntegerField()
    pages = models.IntegerField()
    language = models.CharField(max_length=20)
    image = models.ImageField(upload_to='company')