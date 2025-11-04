from django.db import models

# Create your models here.
class VisitCount(models.Model):
    count = models.IntegerField(default=0)

    def __str__(self):
        return f"Licznik Odwiedzin: {self.count}"

    class Meta:
        verbose_name_plural = "Visit Counts"