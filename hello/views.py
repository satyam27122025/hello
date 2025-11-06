from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages

def jjjj(request):
    return render(request,"jjjj.html")

def login_view(request):
    return render(request, 'login.html')



def register(request):
    if request.method == 'POST':
        username = request.POST.get('Username')   # Match HTML form field name
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request, 'Email already exists')
                return redirect('register')
            elif User.objects.filter(username=username).exists():
                messages.info(request, 'Username already exists')
                return redirect('register')
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                user.save()
                messages.success(request, 'Account created successfully!')
                return redirect('login')
        else:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

    return render(request, 'register.html')