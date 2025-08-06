from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.FloatField()
    discount_percent = models.PositiveIntegerField(default=0)

    def discounted_price(self):
        return round(self.price * (100 - self.discount_percent) / 100, 2)

    def __str__(self):
        return self.title

