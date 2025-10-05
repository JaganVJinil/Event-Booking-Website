from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, Event, Booking
import threading
from django.core.mail import send_mail
from django.conf import settings


# -------- Signup --------
def signup_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
        else:
            user = User.objects.create_user(email=email, name=name, password=password, role=role)
            messages.success(request, "Signup successful! Please login.")
            return redirect("login_page")

    return render(request, "signup.html")


# -------- Login --------
def login_page(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            # Redirect based on role
            if user.role == "admin":
                return redirect("admin_events")
            else:
                return redirect("events_page")
        else:
            messages.error(request, "Invalid credentials")

    return render(request, "login.html")



# -------- Logout --------
def logout_page(request):
    from django.http import HttpResponseRedirect
    logout(request)
    response = HttpResponseRedirect("/login/")
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


# -------- Events List (User) --------
@login_required
def events_page(request):
    events = Event.objects.all()
    response = render(request, "events.html", {"events": events})
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


# -------- Book Event --------
@login_required
def book_event(request, event_id):
    event = Event.objects.get(id=event_id)
    if request.method == "POST":
        seats = int(request.POST.get("seats"))
        if seats <= event.available_seats:
            Booking.objects.create(user=request.user, event=event, seats_booked=seats)
            event.available_seats -= seats
            event.save()
            messages.success(request, "Booking successful!")

            # Send email asynchronously
            threading.Thread(
                target=send_booking_email,
                args=(request.user.email, request.user.name, event.title, seats)
            ).start()

        else:
            messages.error(request, "Not enough seats available")
    return redirect("events_page")



# -------- My Bookings --------
@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    response = render(request, "bookings.html", {"bookings": bookings})
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


# -------- Admin Event Management --------
@login_required
def admin_events(request):
    if request.user.role != "admin":
        return redirect("events_page")

    events = Event.objects.all()
    response = render(request, "admin_events.html", {"events": events})
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Event

@login_required
def create_event(request):
    if request.method == "POST":
        title = request.POST.get("title")
        location = request.POST.get("location")
        date = request.POST.get("date")
        seats = request.POST.get("seats")

        Event.objects.create(
            title=title,
            location=location,
            date=date,
            total_seats=seats,
            available_seats=seats,
        )
        return redirect("admin_events")
    response = render(request, "create_event.html")
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@login_required
def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == "POST":
        event.title = request.POST.get("title")
        event.location = request.POST.get("location")
        event.date = request.POST.get("date")
        event.total_seats = request.POST.get("seats")
        event.available_seats = request.POST.get("seats")  # reset availability
        event.save()
        return redirect("admin_events")
    response = render(request, "edit_event.html", {"event": event})
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@login_required
def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    from django.http import HttpResponseRedirect
    response = HttpResponseRedirect("/admin-events/")
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

def send_booking_email(user_email, user_name, event_title, seats):
    send_mail(
        subject=f"Booking Confirmation for {event_title}",
        message=f"Hi {user_name},\n\nYour booking for {event_title} ({seats} seats) is confirmed.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user_email],
    )