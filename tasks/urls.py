from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('toggle/<int:pk>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
    
    # Add this line to map the signup template tag smoothly
    path('accounts/signup/', views.signup, name='signup'),
    path('accounts/logout/', views.custom_logout, name='logout'),  # Map the custom logout view
]