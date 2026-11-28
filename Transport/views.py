from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from .models import Booking
from .forms import BookingForm

def home(request):
    return render(request, "index.html")

@login_required 
def dashboard(request):
    upcoming = Booking.objects.filter(status="Approved").order_by("date")
    return render(request, "bookings/dashboard.html", {"upcoming": upcoming})

@login_required
def request_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.requester = request.user
            booking.save()
            return redirect("booking_list")
    else:
        form = BookingForm()
    return render(request, "bookings/request_booking.html", {"form": form})

@login_required
def booking_list(request):
    bookings = Booking.objects.all().order_by("-date")
    return render(request, "bookings/booking_list.html", {"bookings": bookings})

@require_POST
@user_passes_test(lambda u: u.is_staff)
def approve_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = "Approved"
    booking.save()
    return redirect("booking_list")

@user_passes_test(lambda u: u.is_staff)
def reject_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = "Rejected"
    booking.save()
    return redirect("booking_list")
