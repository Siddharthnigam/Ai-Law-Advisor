from django.urls import path
from . import views

urlpatterns = [
    path('submit-query/', views.submit_query, name='submit_query'),
    path('queries/', views.get_queries, name='get_queries'),
    path('dashboard/', views.get_dashboard, name='get_dashboard'),
    path('health/', views.health_check, name='health_check'),
    path('categories/', views.get_categories, name='get_categories'),
]