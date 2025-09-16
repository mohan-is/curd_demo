from django.db import models

# Create your models here.

class Patients(models.Model):
    Name=models.CharField(max_length=40,default='')
    Age=models.IntegerField(default='')
    Blood_group=models.CharField(max_length=5,default='')
    City=models.CharField(max_length=50,default='')
    Phone_number=models.IntegerField(default='')


    def __str__(self):
        return self.Name