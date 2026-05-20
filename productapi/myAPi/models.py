from django.db import models

# Create your models here.
class product_data(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    description=models.CharField(max_length=500)
    price=models.FloatField()
    stock=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)

