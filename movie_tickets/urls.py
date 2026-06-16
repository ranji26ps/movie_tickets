from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from booking import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Homepage
    path('', views.movie_list, name='movie_list'),
    
    # Booking page
    path('book/<int:movie_id>/', views.book_movie, name='book_movie'),
    
    # Receipt page
    path('receipt/<int:booking_id>/', views.booking_receipt, name='booking_receipt'),
]

# Media files load aavan ulla setting (Ithu URL pattern-in veliyil aanu nallathu)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)