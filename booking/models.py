from django.db import models

class Studio(models.Model):
    GENRE_CHOICES = [
        ('rock', 'Rock'),
        ('pop', 'Pop'),
        ('jazz', 'Jazz'),
        ('hiphop', 'Hip-Hop'),
        ('electronic', 'Electronic'),
        ('general', 'General'),
    ]
    name = models.CharField(max_length=100)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES, default='general')
    description = models.TextField()
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=0)
    capacity = models.IntegerField(default=5)
    image = models.ImageField(upload_to='studios/', blank=True, null=True)  # FIX: URLField → ImageField
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class TimeSlot(models.Model):
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='timeslots')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.studio.name} - {self.date} {self.start_time}-{self.end_time}"

    class Meta:
        ordering = ['date', 'start_time']


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('done', 'Selesai'),
    ]
    timeslot = models.OneToOneField(TimeSlot, on_delete=models.CASCADE, related_name='booking')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.timeslot}"

    class Meta:
        ordering = ['-created_at']