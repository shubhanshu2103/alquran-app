from django.urls import path
from . import views

app_name = 'alquran'

urlpatterns = [
    path('search/verses/', views.search_verses, name='search_verses'),
    path('search/surahs/', views.search_surahs, name='search_surahs'),
]
