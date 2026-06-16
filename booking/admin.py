from django.contrib import admin
from .models import Movie, TicketBooking, District, Theater

# 1. Theater-il District koodi display cheyyan
@admin.register(Theater)
class TheaterAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'total_seats')
    list_filter = ('district',) # District vechu filter cheyyam

# 2. TicketBooking-il details ellam kanikkan
@admin.register(TicketBooking)
class TicketBookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'movie', 'theater', 'tickets_count')
    list_filter = ('movie', 'theater') # Movie/Theater vechu filter cheyyam

# 3. Movie list-il details kanikkan
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')

# 4. District
admin.site.register(District)