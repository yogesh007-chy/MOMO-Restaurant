from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
    profile_pic=models.ImageField(upload_to='profile_images')
    phone=models.CharField(max_length=20)
    address=models.CharField(max_length=200)
    bio=models.TextField(null=True)
    dob=models.DateField(null=True)
    created_date=models.DateField(auto_now_add=True)
