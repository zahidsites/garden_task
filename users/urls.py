from django.urls import path
from users.views import loginForm, logoutForm, signUp
urlpatterns = [
    path('login/', loginForm, name='loginform'),
    path('logout/', logoutForm, name='logoutform'),
    path('register', signUp, name='signup')
]
