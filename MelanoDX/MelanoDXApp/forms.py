from django.forms import ModelForm

from MelanoDXApp.models import *


class Userform(ModelForm):
    class Meta:
        model=UserTable
        fields=['name','age','place','bloodgroup','phone']
class  Imageform(ModelForm):
    class Meta:
        model=ImageTable
        fields=['image','LOGINID']
class Reportform(ModelForm):
    class Meta:
        model=ReportTable
        fields=['username','age','result','LOGINID']     
class Complaintform(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['complaint','date','LOGINID','replay']   
class Feedbackform(ModelForm):
    class Meta:
        model=FeedbackTable
        fields=['feedback','date','LOGINID']

