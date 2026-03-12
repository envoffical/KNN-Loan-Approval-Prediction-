from django.urls import path
from loanapp import views
urlpatterns=[path('',views.index,name='home')]
