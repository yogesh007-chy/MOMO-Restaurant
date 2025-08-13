from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    title=models.CharField(max_length=200) #veg ,chicken pork
    
    def __str__(self):
        return self.title

class Momo(models.Model):
    name=models.CharField(max_length=200) #steam momo
    category=models.ForeignKey(Category, on_delete=models.CASCADE) #chicken
    mark_price=models.DecimalField(max_digits=8,decimal_places=2,null=True)
    discount_price=models.DecimalField(max_digits=4,decimal_places=2,default=10)
    price=models.DecimalField(max_digits=8,decimal_places=2,editable=False,null=True)
    image=models.ImageField(upload_to="momo_images")


    def save(self,*args, **kwargs):
        self.name=self.name.capitalize()
        self.price=self.mark_price * (1 - self.discount_price/100)
        super().save(*args, **kwargs)
    
    
class Contact(models.Model):
    name=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    email=models.EmailField()
    message=models.TextField()



class Order(models.Model):
    product=models.CharField(max_length=200)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    phone=models.CharField(max_length=200)
    address=models.CharField(max_length=200)
    quantity=models.PositiveSmallIntegerField()
    price=models.CharField(max_length=200)
    total=models.CharField(max_length=200)
    image=models.ImageField(upload_to='order_image')
    is_paid=models.BooleanField(default=False)
    created_date=models.DateField(auto_now=True)
