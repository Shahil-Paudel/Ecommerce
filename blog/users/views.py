from django.shortcuts import render, redirect
from .form import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth  import login, authenticate ,logout
from django.contrib import messages

# Create your views here.
#register view

def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
           user = form.save()
           login(request,user)#auto login after registration
           messages.success(request,"Welcome,your account has been created")
           return redirect('home')
           
        else:
            messages.error(request,"please correct the errors.")
    else:
        form = RegisterForm()

    return render(request,"register.html",{'form': form})
    
    #login view
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,"Login Successfully")

            if user.is_staff:
                return redirect('dashboard_main')
            else:
                return redirect("home")
            
    
            
           
        else:
         messages.error(request,"Invalid username or password")
    else:
         form = AuthenticationForm()

    return render(request,'login.html',{'form':form})


#logout view
def logout_view(request):
    logout(request)
    messages.success(request,"You have been logged out successfully")
    return redirect("login")