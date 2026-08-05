from django.db import models
import uuid


class Visitor(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    PURPOSE_CHOICES = [
        ('Meeting', 'Meeting'),
        ('Interview', 'Interview'),
        ('Delivery', 'Delivery'),
        ('Office Work', 'Office Work'),
        ('Maintenance', 'Maintenance'),
        ('Training', 'Training'),
        ('Personal Visit', 'Personal Visit'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    VISIT_STATUS = [
        ("Not Arrived", "Not Arrived"),
        ("Inside", "Inside"),
        ("Exited", "Exited"),
    ]

    # Personal Details
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    address = models.TextField()

    # Identity Fields
    aadhar_number = models.CharField(max_length=12, unique=True)
    pan_number = models.CharField(max_length=10, unique=True)
    photo = models.ImageField(
    upload_to="visitor_photos/",
    blank=True,
    null=True
)
    # Visit Details
    purpose = models.CharField(max_length=30, choices=PURPOSE_CHOICES)
    whom_to_meet = models.CharField(max_length=100)
    visit_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    check_in = models.DateTimeField(
        blank=True,
        null=True
    )

    check_out = models.DateTimeField(
        blank=True,
        null=True
    )

    current_status = models.CharField(
        max_length=20,
        choices=VISIT_STATUS,
        default="Not Arrived"
    )

    # Visitor Pass Code
    visitor_code = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    
    def duration(self):
        if self.check_in and self.check_out:
            return self.check_out - self.check_in
        return None

    def __str__(self):
        return f"{self.name} - {self.visit_date}"