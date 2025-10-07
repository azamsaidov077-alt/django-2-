from django.urls import path
from . import views
urlpatterns = [
    path('min_son', views.min_son, name='min_son'),
    path('familya_qaytar', views.familya_qaytar, name='max_son'),
    path('parol', views.parol, name='parol'),
]