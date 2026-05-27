from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Studio, TimeSlot, Booking
from .forms import StudioForm, TimeSlotForm, BookingForm, BookingStatusForm
import datetime

# ─── PUBLIC VIEWS ───────────────────────────────────────────

def home(request):
    studios = Studio.objects.filter(is_active=True)
    total_studios = Studio.objects.filter(is_active=True).count()
    total_bookings = Booking.objects.filter(status='confirmed').count()
    return render(request, 'public/home.html', {
        'studios': studios,
        'total_studios': total_studios,
        'total_bookings': total_bookings,
    })

def studio_detail(request, pk):
    studio = get_object_or_404(Studio, pk=pk, is_active=True)
    today = datetime.date.today()
    timeslots = TimeSlot.objects.filter(studio=studio, date__gte=today, is_available=True).order_by('date', 'start_time')
    return render(request, 'public/studio_detail.html', {
        'studio': studio,
        'timeslots': timeslots,
    })

def booking_create(request, slot_pk):
    timeslot = get_object_or_404(TimeSlot, pk=slot_pk, is_available=True)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.timeslot = timeslot
            booking.save()
            timeslot.is_available = False
            timeslot.save()
            messages.success(request, 'Booking berhasil! Kami akan segera konfirmasi.')
            return redirect('booking_success', pk=booking.pk)
    else:
        form = BookingForm()
    return render(request, 'public/booking_form.html', {
        'form': form,
        'timeslot': timeslot,
    })

def booking_success(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'public/booking_success.html', {'booking': booking})

def about(request):
    return render(request, 'public/about.html')

# ─── AUTH VIEWS ─────────────────────────────────────────────

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Username atau password salah, atau bukan admin.')
    return render(request, 'admin_panel/login.html')

def admin_logout(request):
    logout(request)
    return redirect('home')

# ─── ADMIN DASHBOARD ────────────────────────────────────────

@login_required
def dashboard(request):
    total_studios = Studio.objects.count()
    total_slots = TimeSlot.objects.count()
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    recent_bookings = Booking.objects.select_related('timeslot__studio').order_by('-created_at')[:5]
    return render(request, 'admin_panel/dashboard.html', {
        'total_studios': total_studios,
        'total_slots': total_slots,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'recent_bookings': recent_bookings,
    })

# ─── ADMIN STUDIO CRUD ──────────────────────────────────────

@login_required
def studio_list(request):
    studios = Studio.objects.all()
    return render(request, 'admin_panel/studio/list.html', {'studios': studios})

@login_required
def studio_add(request):
    form = StudioForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Studio berhasil ditambahkan!')
        return redirect('admin_studio_list')
    return render(request, 'admin_panel/studio/form.html', {'form': form, 'title': 'Tambah Studio'})

@login_required
def studio_edit(request, pk):
    studio = get_object_or_404(Studio, pk=pk)
    form = StudioForm(request.POST or None, request.FILES or None, instance=studio)
    if form.is_valid():
        form.save()
        messages.success(request, 'Studio berhasil diupdate!')
        return redirect('admin_studio_list')
    return render(request, 'admin_panel/studio/form.html', {'form': form, 'title': 'Edit Studio', 'studio': studio})

@login_required
def studio_delete(request, pk):
    studio = get_object_or_404(Studio, pk=pk)
    if request.method == 'POST':
        studio.delete()
        messages.success(request, 'Studio berhasil dihapus!')
        return redirect('admin_studio_list')
    return render(request, 'admin_panel/studio/delete.html', {'obj': studio, 'type': 'Studio'})

# ─── ADMIN TIMESLOT CRUD ────────────────────────────────────

@login_required
def slot_list(request):
    slots = TimeSlot.objects.select_related('studio').all()
    return render(request, 'admin_panel/slot/list.html', {'slots': slots})

@login_required
def slot_add(request):
    form = TimeSlotForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Slot waktu berhasil ditambahkan!')
        return redirect('admin_slot_list')
    return render(request, 'admin_panel/slot/form.html', {'form': form, 'title': 'Tambah Slot Waktu'})

@login_required
def slot_edit(request, pk):
    slot = get_object_or_404(TimeSlot, pk=pk)
    form = TimeSlotForm(request.POST or None, instance=slot)
    if form.is_valid():
        form.save()
        messages.success(request, 'Slot waktu berhasil diupdate!')
        return redirect('admin_slot_list')
    return render(request, 'admin_panel/slot/form.html', {'form': form, 'title': 'Edit Slot Waktu', 'slot': slot})

@login_required
def slot_delete(request, pk):
    slot = get_object_or_404(TimeSlot, pk=pk)
    if request.method == 'POST':
        slot.delete()
        messages.success(request, 'Slot waktu berhasil dihapus!')
        return redirect('admin_slot_list')
    return render(request, 'admin_panel/slot/delete.html', {'obj': slot, 'type': 'Slot Waktu'})

# ─── ADMIN BOOKING CRUD ─────────────────────────────────────

@login_required
def booking_list(request):
    status_filter = request.GET.get('status', '')
    bookings = Booking.objects.select_related('timeslot__studio').all()
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    return render(request, 'admin_panel/booking/list.html', {
        'bookings': bookings,
        'status_filter': status_filter,
    })

@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    form = BookingStatusForm(request.POST or None, instance=booking)
    if form.is_valid():
        form.save()
        messages.success(request, 'Status booking berhasil diupdate!')
        return redirect('admin_booking_list')
    return render(request, 'admin_panel/booking/detail.html', {'booking': booking, 'form': form})

@login_required
def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.timeslot.is_available = True
        booking.timeslot.save()
        booking.delete()
        messages.success(request, 'Booking berhasil dihapus!')
        return redirect('admin_booking_list')
    return render(request, 'admin_panel/booking/delete.html', {'obj': booking, 'type': 'Booking'})

def booking_check(request):
    bookings = None
    searched = False
    email = ''
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            bookings = Booking.objects.filter(email=email).select_related('timeslot__studio').order_by('-created_at')
            searched = True
    return render(request, 'public/booking_check.html', {
        'bookings': bookings,
        'searched': searched,
        'email': email,
    })
