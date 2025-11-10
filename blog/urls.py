from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView


from .views import home, register

urlpatterns =[
    path('home/', home),
    path('register/', register),
    path('login/', LoginView.as_view(template_name='login.html'), name='login')
]