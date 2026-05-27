from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from booking import views

urlpatterns = [
    path('django-admin/', admin.site.urls),

    # PUBLIC
    # PUBLIC
    path('', views.home, name='home'),
    path('studio/<int:pk>/', views.studio_detail, name='studio_detail'),
    path('booking/<int:slot_pk>/', views.booking_create, name='booking_create'),
    path('booking/success/<int:pk>/', views.booking_success, name='booking_success'),
    path('cek-booking/', views.booking_check, name='booking_check'),  # ← TAMBAH INI
    path('about/', views.about, name='about'),

    # AUTH
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),

    # DASHBOARD
    path('admin-panel/dashboard/', views.dashboard, name='dashboard'),

    # STUDIO CRUD
    path('admin-panel/studios/', views.studio_list, name='admin_studio_list'),
    path('admin-panel/studios/add/', views.studio_add, name='admin_studio_add'),
    path('admin-panel/studios/<int:pk>/edit/', views.studio_edit, name='admin_studio_edit'),
    path('admin-panel/studios/<int:pk>/delete/', views.studio_delete, name='admin_studio_delete'),

    # SLOT CRUD
    path('admin-panel/slots/', views.slot_list, name='admin_slot_list'),
    path('admin-panel/slots/add/', views.slot_add, name='admin_slot_add'),
    path('admin-panel/slots/<int:pk>/edit/', views.slot_edit, name='admin_slot_edit'),
    path('admin-panel/slots/<int:pk>/delete/', views.slot_delete, name='admin_slot_delete'),

    # BOOKING CRUD
    path('admin-panel/bookings/', views.booking_list, name='admin_booking_list'),
    path('admin-panel/bookings/<int:pk>/', views.booking_detail, name='admin_booking_detail'),
    path('admin-panel/bookings/<int:pk>/delete/', views.booking_delete, name='admin_booking_delete'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)