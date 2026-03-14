from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    USER_TYPE = (
        ('admin','Admin'),
        ('staff','Staff'),
        ('student','Student')
    )

    user_type = models.CharField(max_length=100,choices=USER_TYPE)

    def __str__(self):
        return self.username

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Student(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='user_image/')
    
    def __str__(self):
        return self.user.username
    

class Staff(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    qualification = models.CharField(max_length=100)    

    def __str__(self):
        return f"{self.user.username} ({self.department.name})"