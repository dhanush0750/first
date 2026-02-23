from django.urls import path
from rcb.views import *

app_name='ndx'

urlpatterns=[
    path('caption/', caption, name='caption'),
    path('vicecaption/', vicecaption, name='vicecaption')
]