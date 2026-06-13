from .views import LoginView, LogoutView, SignUpView
from django.urls import path
from posts import views
app_name = 'users'
urlpatterns = [
    path('register/', SignUpView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]