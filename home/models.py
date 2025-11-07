from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Reg_tbl(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    mobile=models.CharField(max_length=50,null=True,blank=True)
    email=models.CharField(max_length=50,null=True,blank=True)
    password=models.EmailField(max_length=50,null=True,blank=True)

class Room_tbl(models.Model):
    rnum=models.IntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    sharing=models.CharField(max_length=50,null=True,blank=True)
    desp=models.TextField()
    image=models.ImageField(upload_to='')

class Announ_tbl(models.Model):
    dates=models.CharField(max_length=50)
    title=models.CharField(max_length=50)
    des=models.CharField(max_length=200,null=True,blank=True)
    

class Student(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    mobile=models.CharField(max_length=50,null=True,blank=True)
    email=models.CharField(max_length=50,null=True,blank=True)
    add=models.CharField(max_length=200,null=True,blank=True)
    rumnum=models.CharField(max_length=20,null=True,blank=True)
    amount=models.DecimalField(max_digits=30,decimal_places=2)

    def __str__(self):
        return self.name 

class Complaints(models.Model):
    date=models.CharField(max_length=50)
    complaints=models.CharField(max_length=50)
    images=models.ImageField(upload_to='')