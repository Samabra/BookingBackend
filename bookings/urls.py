from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import (
    LocationViewSet, SportViewSet, CourtViewSet,
    BookingViewSet, SportPricesViewSet, LocationPeakTimesViewSet,
    check_availability
)

router = DefaultRouter()
router.register('locations', LocationViewSet)
router.register('sports', SportViewSet)
router.register('courts', CourtViewSet)
router.register('bookings', BookingViewSet)
router.register('sportprices', SportPricesViewSet)
router.register('peaktimes', LocationPeakTimesViewSet)

urlpatterns = router.urls + [
    path('availability/', check_availability),
]
