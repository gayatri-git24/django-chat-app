from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "home.html")


def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")


def login_user(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        return render(request, "login.html", {"error": "Invalid Credentials"})

    return render(request, "login.html")


'''@login_required
def dashboard(request):
    return render(request, "dashboard.html")'''
@login_required
def dashboard(request):
    users = User.objects.exclude(username=request.user.username)

    print("Logged in user:", request.user.username)
    print("Users:", users)

    return render(
        request,
        "dashboard.html",
        {
            "users": users
        }
    )


def logout_user(request):
    logout(request)
    return redirect("login")