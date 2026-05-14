from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("request_booking/", views.request_booking, name="request_booking"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("bookings/", views.booking_list, name="booking_list"),
    path("bookings/<int:booking_id>/approve/", views.approve_booking, name="approve_booking"),
    path("bookings/<int:booking_id>/reject/", views.reject_booking, name="reject_booking"),
]
