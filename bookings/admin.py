from django.contrib import admin
from .models import Court, Booking, Location, Sport, SportPrices, LocationPeakTimes

# Register your models here.
admin.site.register(Court)
admin.site.register(Booking)
admin.site.register(Location)
admin.site.register(Sport)
admin.site.register(SportPrices)
admin.site.register(LocationPeakTimes)