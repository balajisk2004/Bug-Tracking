from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('bugs/', views.bug_list, name='bug_list'),
    path('bugs/create/', views.bug_create, name='bug_create'),
    path('bugs/<int:pk>/', views.bug_detail, name='bug_detail'),
    path('bugs/<int:pk>/update/', views.bug_update, name='bug_update'),
    path('bugs/<int:pk>/delete/', views.bug_delete, name='bug_delete'),
    path('bugs/<int:pk>/status/<str:status>/', views.update_bug_status, name='update_bug_status'),
    path('filter/<str:status>/', views.filter_bugs_by_status, name='filter_bugs_by_status'),
]