from django.urls import path
from .views import main, person_list
urlpatterns = [
    path('', main, name='main'),
    path('persons/', person_list, name='person_list'),
]