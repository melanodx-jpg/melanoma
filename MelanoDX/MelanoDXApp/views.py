from django.http import HttpResponse
from django.shortcuts import render
from django.views import View

from MelanoDXApp.models import *
# Create your views here.


class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post(self,request):
        username1=request.POST['username']
        password1=request.POST['password']
        try:
            user=LoginTable.objects.get(Username=username1,Password=password1)
            request.session['lid']=user.id
            if user.Usertype=='admin':
                return render(request,'home.html')
        except LoginTable.DoesNotExist:
                return render (request, 'login.html',{'error': 'Invalid username or password'})




class Complaint(View):
    def get(self, request):
        obj=ComplaintTable.objects.all()

        return render(request, "complaint.html",{'complaint':obj})
     
class Feedback(View):
    def get(self,request):
        obj=FeedbackTable.objects.all()
        print(obj)
        return render(request, "feedback.html",{'feedback':obj}) 
    
class Replay(View):
    def get(self,request):
        return render(request, "replay.html")    
class Home(View):
    def get(self,request):
        return render(request, "Home.html")
    
class manageuser(View):
    def get(self,request):
        obj = UserTable.objects.all()
        return render(request, "manageuser.html", {'val': obj})
class compreply(View):
    def post(self,request,complaint_id):
        reply = request.POST['replay']
        obj = ComplaintTable.objects.get(id=complaint_id)
        obj.Reply=reply
        obj.save()
        return HttpResponse('''<script>alert("reply sended successfully");window.location='/Complaint'</script>''')

class deleteuser(View):
    def get(self, request, id):
        obj = LoginTable.objects.get(id=id)
        obj.delete()
        return HttpResponse('''<script>alert("deleted successfully");window.location='/manageuser'</script>''')
