from django.urls import path

from MelanoDXApp.views import *


urlpatterns = [
    path('LoginPage', LoginPage.as_view(), name="LoginPage"),
    path('Complaint', Complaint.as_view(), name="complaint"),
    path('Feedback', Feedback.as_view(), name="feedback"),
    path('Replay', Replay.as_view(), name=" Replay"),
    
]
