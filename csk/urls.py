from django.urls import path
from csk.views import *

app_name='any'

urlpatterns=[
    path('caption/', caption, name='caption'),
    path('vicecaption/', vicecaption, name='vicecaption')
]