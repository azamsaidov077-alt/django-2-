from django.urls import path
from . import views
urlpatterns = [
    path("teskari_soz",views.teskari_soz),
    path("baho",views.baho),
    path("sana",views.sana),
]


