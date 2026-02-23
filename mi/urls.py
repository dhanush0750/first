from django.urls import path
from mi.views import *

app_name='nsxins'

urlpatterns=[
    path('caption/',caption,name='caption'),
    path('vicecaption/',vicecaption, name='vicecaption')
]