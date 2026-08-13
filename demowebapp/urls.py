from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup, name='signup'),
    path('loginpage/', views.loginpage, name='loginpage'),
    path('usercreate/',views.usercreate,name='usercreate'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('adminhome',views.adminhome,name='adminhome')
]