from django.db import models

# Create your models here.

class Moviedata(models.Model):
    moviename = models.CharField(max_length=200)
    hero = models.CharField(max_length=100)
    heroine = models.CharField(max_length=100)
    rating = models.FloatField()
    releasedate = models.DateField()
    genre = models.CharField()
    img = models.TextField()

class Employee(models.Model):
    empname = models.CharField()
    empdept = models.CharField()
    empid = models.IntegerField()
    empsal= models.IntegerField()
    empjoindate = models.DateField()
    empexp = models.IntegerField()

class User(models.Model):
    name = models.CharField()
    email = models.CharField()
    password = models.CharField()
    mobileno = models.IntegerField()
