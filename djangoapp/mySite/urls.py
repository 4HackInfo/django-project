from django.urls import path
from . import views

urlpatterns = [
    path('', views.public, name='public'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_session, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('feedback/<int:feedback_id>/', views.view_feedback, name='view_feedback'),
]