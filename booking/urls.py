from django.urls import path
from . import views

app_name = 'booking' # Namespace kodukkunnu

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('book/<int:movie_id>/', views.book_movie, name='book_movie'),
    path('receipt/<int:booking_id>/', views.booking_receipt, name='booking_receipt'),
]