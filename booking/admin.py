from django.contrib import admin
from .models import Studio, TimeSlot, Booking

@admin.register(Studio)
class StudioAdmin(admin.ModelAdmin):
    list_display = ['name', 'genre', 'price_per_hour', 'capacity', 'is_active']
    list_filter = ['genre', 'is_active']
    search_fields = ['name']

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['studio', 'date', 'start_time', 'end_time', 'is_available']
    list_filter = ['studio', 'is_available']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'timeslot', 'status', 'created_at']
    list_filter = ['status']
