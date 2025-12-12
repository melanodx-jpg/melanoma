from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username=models.CharField(max_length=50,null=True,blank=True)
    Password=models.CharField(max_length=50,null=True,blank=True)
    Usertype=models.CharField(max_length=50,null=True,blank=True)

class UserTable(models.Model):
    Name=models.CharField(max_length=50,null=True,blank=True)
    Age=models.BigIntegerField(null=True,blank=True)
    Place=models.CharField(max_length=50,null=True,blank=True)
    Bloodgroup=models.CharField(max_length=50,null=True,blank=True)
    Phone=models.BigIntegerField(null=True,blank=True)
    LOGIN = models.ForeignKey(LoginTable, on_delete=models.CASCADE)

class ReportTable(models.Model):
    Result= models.CharField(max_length=50,null=True,blank=True)
    USER=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    Date=models.DateField(auto_now=True,null=True,blank=True)
    Description=models.CharField(max_length=50,null=True,blank=True)

class ComplaintTable(models.Model):
    Complaint=models.CharField(max_length=100,null=True,blank=True) 
    Date=models.DateField(auto_now=True,null=True,blank=True)
    USER=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    Reply=models.CharField(max_length=100,null=True,blank=True)

class FeedbackTable(models.Model):
    Feedback=models.CharField(max_length=100,null=True,blank=True) 
    Date=models.DateField(auto_now=True,null=True,blank=True)
    USER=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)