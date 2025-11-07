from django.urls import path
from characters.views import *
app_name='poojitha'
urlpatterns=[
    path('poojitha/',poojitha,name='poojitha'),
]