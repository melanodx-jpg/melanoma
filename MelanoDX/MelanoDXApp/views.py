from django.shortcuts import render
from django.views import View

from MelanoDXApp.models import LoginTable
# Create your views here.


class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post(self,request):
        username=request.POST['username']
        password=request.POST['password']
        try:
            user=LoginTable.objects.get(username=username,password=password)
            request.section['lid']=user.id
            if user.usertype=='user':
                return render(request,'adminhome.html')
        except LoginTable.DoesNotExist:
                return render (request, 'loginpage,html',{'error': 'Invalid username or password'})




class Complaint(View):
    def get(self, request):
        return render(request, "complaint.html")
     
class Feedback(View):
    def get(self,request):
        return render(request, "feedback.html") 
class Replay(View):
    def get(self,request):
        return render(request, "replay.html")    