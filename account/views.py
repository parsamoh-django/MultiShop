import random
from django.contrib.auth import authenticate, login, logout
from django.db.models import Model
from django.shortcuts import render, redirect
from django.views import View
from .forms import LoginForm, OtpLoginForm, CheckOtpForm
from .sms import send_sms
from django.utils.crypto import get_random_string
from .models import Otp, User
from django.urls import reverse
from uuid import uuid4


class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, 'account/login.html', {'form': form})
    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                return redirect('home:home')
            else:
                form.add_error("username", "invalid user data")
        else:
            form.add_error("username", "invalid data")

        return render(request, 'account/login.html', {'form': form})


class OtpLoginView(View):
    def get(self, request):
        form = OtpLoginForm()
        return render(request, 'account/otp_login.html', {'form': form})
    def post(self, request):
        form = OtpLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            phone = cd['phone']
            sms_code = random.randint(1000, 9999)
            send_sms(phone, sms_code)
            token = str(uuid4())
            Otp.objects.create(phone=phone, code=sms_code, token=token)
            print(sms_code)
            return redirect(reverse('account:check_otp') + f'?token={token}')
        else:
            form.add_error("phone", "invalid data")

        return render(request, 'account/otp_login.html', {'form': form})


class CheckOtpView(View):
    def get(self, request):
        form = CheckOtpForm()
        return render(request, 'account/check_otp.html', {'form': form})
    def post(self, request):
        token = request.GET.get('token')
        form = CheckOtpForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            if Otp.objects.filter(code=cd['code'], token=token).exists():
                otp = Otp.objects.get(token=token)
                user, is_created = User.objects.get_or_create(phone=otp.phone)
                user.backend = "django.contrib.auth.backends.ModelBackend"
                login(request, user)
                otp.delete()
                return redirect(reverse('home:home'))
        else:
            form.add_error("phone", "invalid data")

        return render(request, 'account/check_otp.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect(reverse('home:home'))


