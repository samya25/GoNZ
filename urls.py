from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('tours/', views.TourList.as_view(), name='tours'),
    path('tours/new/', views.TourCreate.as_view(), name='tour-create'),
    path('tours/<int:pk>/edit/', views.TourUpdate.as_view(), name='tour-edit'),
    path('agents/', views.AgentList.as_view(), name='agents'),
    path('agents/<int:pk>/', views.AgentUpdate.as_view(), name='agent-edit'),
    path('signup/', views.SignUp.as_view(), name='signup'),
    path('', views.TourList.as_view(), name='home'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
