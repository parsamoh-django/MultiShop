from django.urls import path
from . import views

app_name = 'account'
urlpatterns = [
    path('login/', views.LoginView.as_view(), name='password_login'),
    path('otplogin/', views.OtpLoginView.as_view(), name='otp_login'),
    path('checkotp/', views.CheckOtpView.as_view(), name='check_otp'),
    path('logout/', views.user_logout, name='user_logout'),
]