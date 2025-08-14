from django.db import models

# Create your models here.
class userdata(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    Contact=models.IntegerField()
    Gender=models.CharField(max_length=100)
    Password=models.CharField(max_length=100)
    class Meta:
        db_table="userdata"

class basedata(models.Model):
    Name=models.CharField(max_length=100)
    GurdianName=models.CharField(max_length=100)
    RollNo=models.IntegerField()
    Section=models.CharField(max_length=100)
    Address=models.CharField(max_length=100)
    Contact=models.IntegerField()
    Email=models.EmailField()
    Gender=models.CharField(max_length=100)
    Country=models.CharField(max_length=100)
    class Meta:
        db_table="basedata"

class pic(models.Model):
    name=models.CharField(max_length=50)
    url=models.ImageField()
    class Meta:
        db_table="pic"
