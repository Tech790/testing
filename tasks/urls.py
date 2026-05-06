from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # TASKS
    path('task/create/', views.create_task, name='create-task'),
    path('task/update/<int:pk>/', views.update_task, name='update-task'),
    path('task/delete/<int:pk>/', views.delete_task, name='delete-task'),
]