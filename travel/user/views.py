from django.shortcuts import render,redirect
from .models import UserRegister
from django.contrib import messages,auth
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.

def register(request):
    return render(request,'register.html')


# user registeration
# --------------------
def user_reg(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 == password2:
            if UserRegister.objects.filter(username=username):
                messages.info(request,'Username Already Taken')
                return redirect('user_register')
            elif UserRegister.objects.filter(email=email):
                messages.info(request,'Email Already Taken')
                return redirect('user_register')
            else:
                user_register = UserRegister.objects.create(
                    username = username,
                    first_name = first_name,
                    last_name = last_name,
                    email = email,
                    password=make_password(password1)
                )
                user_register.save()
                return redirect('uslogin')
        else:
            messages.info(request,'Password not match')
            return redirect('user_register')

    else:
        return render(request,'user_register.html')




def uslogin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = UserRegister.objects.get(username=username)
            if check_password(password, user.password):  # check hashed password
                # Manual login
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                messages.success(request, f'Welcome {user.username}!')
                return redirect('index')
            else:
                messages.error(request, 'Invalid Credentials')
        except UserRegister.DoesNotExist:
            messages.error(request, 'Invalid Credentials')

        return redirect('uslogin')

    return render(request, 'login.html')



def index(request):
    return render(request,'index.html')

def userHome(request):
    return render(request,'userHome.html')