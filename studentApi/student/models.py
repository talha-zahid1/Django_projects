from django.db import models
from django.contrib.auth.models import User
class students(models.Model):
    roll_no=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    father_name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField()
    address=models.CharField(max_length=100)
    p_no=models.CharField(max_length=11)
    cnic=models.CharField(max_length=100)
    enroll_date=models.DateTimeField(auto_now_add=True)

    
    

