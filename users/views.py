from .forms import UserCreateForm
from django.views import View
from django.shortcuts import render,redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin


class SignUpView(View):

    def get(self, request):
        create_user_form = UserCreateForm()
        print(create_user_form)
        return render(request,'users/register.html', context={'form': create_user_form})

    def post(self, request):
        create_user_form = UserCreateForm(request.POST)
        if create_user_form.is_valid():
            create_user_form.save()
            return redirect('users:login')
        else:
            return render(request, 'users/register.html', context={'form': create_user_form})

class LoginView( View):
    def get(self, request):
        login_form = AuthenticationForm()
        return render(request,'users/login.html', context={'form': login_form})

    def post(self, request):
        login_form = AuthenticationForm(request,data=request.POST)

        if login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            messages.success(request, 'You are successfully logged in')
            print("login boldi")
            return redirect('landing_page')
        else:
            print("login bolmadi")
            return render(request, 'users/login.html', context={'form': login_form})

class LogoutView(LoginRequiredMixin ,View):
    def get(self, request):
        logout(request)
        messages.success(request, 'You are successfully logged out')
        return redirect('landing_page')
