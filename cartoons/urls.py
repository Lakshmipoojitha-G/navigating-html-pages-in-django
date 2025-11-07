from django.urls import path
from cartoons.views import *
app_name='doremon'
urlpatterns=[
    path('doremon/',doremon,name='doremon'),
]