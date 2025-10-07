from django.urls import path
from . import views
urlpatterns = [
    path("juft_toq", views.juft_toq),
    path("katta_son",views.katta_son),
    path("bolish",views.bolish),
]