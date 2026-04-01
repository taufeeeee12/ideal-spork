from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from .form import SignupForm
from django.contrib.auth.decorators import login_required


def signup_view(request):

    if request.method == "POST":

        form = SignupForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(form.cleaned_data['password'])

            user.save()

            return redirect('login/')

    else:
        form = SignupForm()

    return render(request,'signup.html',{'form':form})


def login_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,username=username,password=password)

        if user is not None:

            login(request,user)

            return redirect('home')

    return render(request,'login.html')


@login_required
def home_view(request):
    return render(request,'home.html')


def logout_view(request):
    logout(request)
    return redirect('login')





