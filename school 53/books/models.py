from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    price = models.IntegerField()
    photo = models.ImageField(upload_to = 'images')

    def __str__(self):
        return self.title


    
# Create your models here.
