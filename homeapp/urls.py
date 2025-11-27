from .import views
from django.urls import path

urlpatterns=[
    path('',views.home,name='home'),
    path('search/',views.searching,name='search'),
    path('<slug:c_slug>/',views.home,name='prod'),
    path('<slug:c_slug>/<slug:p_slug>/',views.detail,name='detail')
]