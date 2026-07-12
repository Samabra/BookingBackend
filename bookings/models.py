from django.db import models

class Location(models.Model):
    location_name = models.CharField(max_length=30)
    start_time = models.IntegerField()
    end_time = models.IntegerField()
    def __str__(self):
        return self.location_name



class Sport(models.Model):
    sport_name = models.CharField(max_length=20)
    location = models.ManyToManyField(Location)
    def __str__(self):
        return self.sport_name



class Court(models.Model):
    court_name = models.CharField(max_length=20)
    sport = models.ForeignKey(Sport, on_delete=models.PROTECT)
    location = models.ForeignKey(Location, on_delete=models.PROTECT)
    def __str__(self):
        return self.court_name


class Booking(models.Model):
    court = models.ForeignKey(Court, on_delete=models.PROTECT)
    customer_name = models.CharField(max_length=30)
    date = models.DateField()
    start_time = models.IntegerField()
    end_time = models.IntegerField()
    price = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.customer_name} - {self.date}"


    

class SportPrices(models.Model):
    sport = models.ForeignKey(Sport, on_delete=models.PROTECT)
    location = models.ForeignKey(Location, on_delete=models.PROTECT)
    regular_rate = models.DecimalField(max_digits=4, decimal_places=2)
    peak_rate = models.DecimalField(max_digits=4, decimal_places=2)

    def __str__(self):
        return f"{self.sport} - {self.location}"


class LocationPeakTimes(models.Model):
    location = models.ForeignKey(Location, on_delete=models.PROTECT)
    day_of_week = models.CharField(max_length=10)
    peak_start = models.IntegerField()
    peak_end = models.IntegerField()

    def __str__(self):
        return f"{self.location} - {self.day_of_week}"

