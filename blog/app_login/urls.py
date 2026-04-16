from django.urls import path
from app_login import views



app_name="app_login"
urlpatterns = [

    path('signup/', views.SignUp, name='SignUp'),
    path('login/', views.login_page, name='login_page'),
    path('logout/', views.logout_page, name='logout_page'),
    path('profile/', views.profile, name='profile'),
    path('changeprofile/', views.update, name='update'),
    path('password/', views.passwordchange, name='passwordchange'),
    path('addpic/',views.addprofile_pic,name='addprofile_pic'),
    path('changepic/',views.changepic, name='changepic'),


    
]


