from django.urls import path
from . import views  # Import all views from the current app
from django.views.generic import RedirectView

urlpatterns = [
    # Redirect root to login
    path("", RedirectView.as_view(url="/login/", permanent=False)),

    # -------- Authentication --------
    path("signup/", views.signup_page, name="signup_page"),
    path("login/", views.login_page, name="login_page"),
    path("logout/", views.logout_page, name="logout_page"),

    # -------- User Events --------
    path("events/", views.events_page, name="events_page"),
    path("book/<int:event_id>/", views.book_event, name="book_event"),
    path("bookings/", views.my_bookings, name="my_bookings"),

    # -------- Admin Event Management --------
    path("admin-events/", views.admin_events, name="admin_events"),
    path("admin-events/create/", views.create_event, name="create_event"),
    path("admin-events/edit/<int:event_id>/", views.edit_event, name="edit_event"),
    path("admin-events/delete/<int:event_id>/", views.delete_event, name="delete_event"),
]
