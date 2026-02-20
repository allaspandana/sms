
from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    department = models.CharField(max_length=50)
    year = models.CharField(max_length=10)
    roll_number = models.CharField(max_length=20)
    address = models.CharField(max_length=50)  
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)

    def __str__(self):
        return self.full_name
