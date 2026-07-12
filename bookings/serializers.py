from rest_framework import serializers
from .models import Location, Sport, Court, Booking, SportPrices, LocationPeakTimes


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ['id', 'location_name', 'start_time', 'end_time']


class SportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sport
        fields = ['id', 'sport_name', 'location']


class CourtSerializer(serializers.ModelSerializer):
    class Meta:
        model = Court
        fields = ['id', 'court_name', 'sport', 'location']



class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'court', 'customer_name', 'date', 'start_time', 'end_time', 'price']


class SportPricesSerializer(serializers.ModelSerializer):
    class Meta:
        model = SportPrices
        fields = ['id', 'sport', 'location', 'regular_rate', 'peak_rate']



class LocationPeakTimesSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationPeakTimes
        fields = ['id', 'location', 'day_of_week', 'peak_start', 'peak_end']

