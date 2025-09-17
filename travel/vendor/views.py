from django.shortcuts import render,redirect
from .models import VendorRegister
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password

# Create your views here.
def vendor_register(request):
    if request.method == 'POST':
        admin_name = request.POST['admin_name']
        company_name = request.POST['company_name']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 == password2:
            if VendorRegister.objects.filter(username=username):
                messages.info(request,'username already Taken')
                return redirect('vendor_register')
            elif VendorRegister.objects.filter(email=email):
                messages.info(request,'Email Already Taken')
                return redirect('vendor_register')
            else:
                user = VendorRegister.objects.create(
                    admin_name = admin_name,
                    company_name = company_name,
                    username = username,
                    email = email,
                    password = make_password(password1)
                )
                user.save()
                return redirect('vendor_login')
    else:
        return render(request,'vendor_register.html')


def vendor_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = VendorRegister.objects.get(username=username)
            if check_password(password,user.password):
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('vendrHome')
            else:
                messages.info(request,'Invalid Credentials')
        except VendorRegister.DoesNotExist:
            messages.info(request,'Invalid Credentials')
    else:
        return render(request,'vendor_login.html')



def vendrHome(request):
    return render(request,'vendorHome.html')