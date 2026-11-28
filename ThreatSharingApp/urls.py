from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index.html', views.index, name='index_html'),
    path('AdminLogin', views.AdminLogin, name='AdminLogin'),
    path('AdminLogin.html', views.AdminLogin, name='AdminLogin_html'),
    path('AdminLoginAction', views.AdminLoginAction, name='AdminLoginAction'),
    path('UserLogin', views.UserLogin, name='UserLogin'),
    path('UserLogin.html', views.UserLogin, name='UserLogin_html'),
    path('UserLoginAction', views.UserLoginAction, name='UserLoginAction'),
    path('AddEmp', views.AddEmp, name='AddEmp'),
    path('AddEmp.html', views.AddEmp, name='AddEmp_html'),
    path('AddEmpAction', views.AddEmpAction, name='AddEmpAction'),
    path('AccessPages', views.AccessPages, name='AccessPages'),
    path('AccessPages.html', views.AccessPages, name='AccessPages_html'),
    path('AccessPagesAction', views.AccessPagesAction, name='AccessPagesAction'),
    path('VisualizeThreat', views.VisualizeThreat, name='VisualizeThreat'),
    path('ViewThreats', views.ViewThreats, name='ViewThreats'),
    path('ViewShareThreat', views.ViewShareThreat, name='ViewShareThreat'),
]
