from django .shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from todo.models import TODOO
from . import models
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'signup.html')


def signup(request):
    if request.method =='POST':
        fnn=request.POST.get('fnn')
        emailid=request.POST.get('emailid')
        pwd=request.POST.get('pwd')
        print(fnn,emailid,pwd)
        my_user=User.objects.create_user(fnn,emailid,pwd)
        my_user.save()
        return redirect('/loginn')
    
    return render(request, 'signup.html')



def loginn(request):
    if request.method == 'POST':
        fnn=request.POST.get('fnn')
        pwd=request.POST.get('pwd')
        print(fnn,pwd)
        userr=authenticate(request,username=fnn,password=pwd)
        if userr is not None:
            login(request,userr)
            return redirect('/todopage')
        else:
            return redirect('/loginn')
    return render(request, 'loginn.html')


@login_required(login_url='/loginn')
def todo(request):
    if request.method == 'POST':
        title=request.POST.get('title')
        date=request.POST.get('datetime')
        print(title,date)
        obj=models.TODOO(title=title,datetime=date,user=request.user)
        obj.save()
        user=request.user
        use_specific=models.TODOO.objects.filter(user=user).order_by('-datetime')
        return redirect ('/todopage',{'use_specific':use_specific})

    use_specific=models.TODOO.objects.filter(user=request.user).order_by('-datetime')
    return render(request,'todo.html',{'use_specific':use_specific})


@login_required(login_url='/loginn')
def editpage(request,srno):
    if request.method == 'POST':
        title=request.POST.get('title')
        date=request.POST.get('datetime')
        print(title,date)
        obj=models.TODOO.objects.get(srno=srno)
        obj.title = title
        obj.datetime = date
        obj.save()
        return redirect('/todopage')
    
    obj=models.TODOO.objects.get(srno=srno)
    return render(request,'edit_todo.html',{'obj':obj})


@login_required(login_url='/loginn')
def deletepage(request,srno):
                                # if request.method == 'POST':
                                #     srno=request.POST.get('srno')
        print(srno)
        obj=models.TODOO.objects.get(srno=srno)
        obj.delete()
        return redirect('/todopage')
    

def signout(request):
    logout(request)
    return redirect('/loginn')

