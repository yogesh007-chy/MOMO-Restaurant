from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
        # -------------auth part---------------------
    path("register/",register,name="register"),
    path("login/",log_in,name="log_in"),
    path("logout/",log_out,name="log_out"),
    path("change_password/",change_password,name="change_password"),
    path('profile/',profile,name='profile'),
    path('profile_dashboard/',profile_dashboard,name='profile_dashboard'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name="accounts/password_reset.html"), name='password_reset'),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"), name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('my_order',my_order,name='my_order')
    
]
