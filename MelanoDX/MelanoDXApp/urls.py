from turtle import home
from django.urls import path

from MelanoDXApp.views import *


urlpatterns = [
    path('', LoginPage.as_view(), name="LoginPage"),
    path('Complaint', Complaint.as_view(), name="Complaint"),
    path('Feedback', Feedback.as_view(), name="feedback"),
    path('Replay', Replay.as_view(), name=" Replay"),
    path('Home',Home.as_view(), name="Home"),
    path('manageuser',manageuser.as_view(), name="manageuser"),
    path('compreply/<int:complaint_id>',compreply.as_view(),name='compreply'),
    path('deleteuser/<int:id>', deleteuser.as_view(), name='deleteuser'),





    
]
