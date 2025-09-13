from django.db import models

# Create your models here.
class UserTable(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    age=models.BigIntegerField(null=True,blank=True)
    place=models.CharField(max_length=50,null=True,blank=True)
    bloodgroup=models.CharField(max_length=50,null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
class LoginTable(models.Model):
    username=models.CharField(max_length=50,null=True,blank=True)
    password=models.CharField(max_length=50,null=True,blank=True)
    usertype=models.CharField(max_length=50,null=True,blank=True)
class ImageTable(models.Model):
    image=models.FileField(null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
class ReportTable(models.Model):
    username=models.CharField(max_length=50,null=True,blank=True) 
    age=models.BigIntegerField(null=True,blank=True)     
    result= models.BooleanField(null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class ComplaintTable(models.Model):
    complaint=models.CharField(max_length=100,null=True,blank=True) 
    date=models.DateField(auto_now=True,null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    replay=models.CharField(max_length=100,null=True,blank=True)
class FeedbackTable(models.Model):
    feedback=models.CharField(max_length=100,null=True,blank=True) 
    date=models.DateField(auto_now=True,null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)