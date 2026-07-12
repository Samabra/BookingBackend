from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Location, Sport, Court, Booking, SportPrices, LocationPeakTimes
from .serializers import LocationSerializer, SportSerializer, CourtSerializer, BookingSerializer, SportPricesSerializer, LocationPeakTimesSerializer
from rest_framework.decorators import api_view
from datetime import datetime


# Create your views here.

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer


class SportViewSet(viewsets.ModelViewSet):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer


class CourtViewSet(viewsets.ModelViewSet):
    queryset = Court.objects.all()
    serializer_class = CourtSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class SportPricesViewSet(viewsets.ModelViewSet):
    queryset = SportPrices.objects.all()
    serializer_class = SportPricesSerializer


class LocationPeakTimesViewSet(viewsets.ModelViewSet):
    queryset = LocationPeakTimes.objects.all()
    serializer_class = LocationPeakTimesSerializer

@api_view(['GET'])
def check_availability(request):
    court_id = request.GET.get('court_id')
    date = request.GET.get('date')
    date_obj = datetime.strptime(date, '%Y-%m-%d')
    day_of_week = date_obj.strftime('%A')
    court = Court.objects.get(id=court_id)
    start_time = court.location.start_time
    end_time = court.location.end_time
    peak_window = LocationPeakTimes.objects.filter(location=court.location, day_of_week=day_of_week).first()
    sport_price = SportPrices.objects.filter(location=court.location, sport=court.sport).first()
    results = []

    for hour in range(start_time, end_time):
        conflict_bookings = Booking.objects.filter(
            court=court_id,
            date=date,
            end_time__gt=hour,
            start_time__lte=hour
        )
        if peak_window:
            is_peak = peak_window.peak_start <= hour < peak_window.peak_end
        else:
            is_peak = False
        pricing = sport_price.regular_rate
        if is_peak:
            pricing = sport_price.peak_rate
        
        if conflict_bookings.exists():
            booking = {"time": hour, "isAvailable": False, "price": pricing}
        else:
            booking = {"time": hour, "isAvailable": True, "price": pricing}
        
        results.append(booking)

    return Response(results)
    
