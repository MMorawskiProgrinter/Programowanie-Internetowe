from django.db import models

# Create your models here.
class Book(models.Model):
    author = models.CharField(max_length=30)
    title = models.CharField(max_length=50)
    publication_date = models.DateField()

    def __str__(self):
        return self.title