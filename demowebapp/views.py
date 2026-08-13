from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
def home(request):
    return render(request, 'home.html')

@login_required(login_url='loginpage')
def about(request):
    # if 'uid' in request.session:
    #     return render(request, 'about.html')
    # else:
    #     return render(request,'login.html')
    # if request.user.is_authenticated:
    #     return render(request,'about.html')
    # else:
    #     return render(request,'login.html')
    return render(request,'about.html')
def signup(request):
    return render(request, 'signup.html')
def loginpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = auth.authenticate(username=username, password=password)

        if user is not None:
            if user.is_staff:
                login(request,user)
                return redirect('adminhome')
            else:
                auth.login(request, user)
                messages.info(request, f"Welcome {username}")
                return redirect('about')

        else:
            messages.info(request, "Invalid username or password")
            return redirect('loginpage')

    return render(request, "login.html")

def usercreate(request):
    
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        password = request.POST['password']
        cpassword = request.POST['cpassword']
        email = request.POST['email']

        if password == cpassword:

            if User.objects.filter(username=username).exists():
                messages.info(request, "This username already exists!")
                return redirect('signup')

            else:
                user = User.objects.create_user(
                    first_name=fname,
                    last_name=lname,
                    username=username,
                    password=password,
                    email=email
                )
                user.save()
                messages.success(request, "Account created successfully!")
                return redirect('loginpage')

        else:
            messages.info(request, "Passwords do not match!")
            return redirect('signup')

    return redirect('signup')

def user_logout(request):
    # if request.user.is_authenticated:
#    request.session['uid'] = ""
        auth.logout(request)
        return redirect('home')

def adminhome(request):
    return render(request,'admin.html')