from django.urls import path

from . import views

app_name = 'social_media_app'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('signup', views.SignupView.as_view(), name='signup'),
    path('login', views.LoginView.as_view(), name='login'),
    path('logout', views.LogoutView.as_view(), name='logout'),
    path('find-people', views.FindPeopleView.as_view(), name='find_people'),
    path('connection-action', views.ConnectionActionView.as_view(),
         name='connection_action'),
]
