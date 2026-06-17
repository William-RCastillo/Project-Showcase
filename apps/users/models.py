from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ADMIN = 'ADMIN'
    MANAGER = 'MANAGER'
    STAFF = 'STAFF'
    
    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (MANAGER, 'Warehouse Manager'),
        (STAFF, 'Warehouse Staff'),
    ]
    
    role = models.CharField(
        max_length=15,
        choices=ROLE_CHOICES,
        default=STAFF,
        help_text="Designated role for this user within the inventory system."
    )
    phone_number = models.CharField(
        max_length=15, 
        blank=True, 
        null=True,
        help_text="Contact phone number."
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    @property
    def is_admin(self):
        return self.role == self.ADMIN or self.is_superuser
        
    @property
    def is_manager(self):
        return self.role in (self.ADMIN, self.MANAGER) or self.is_superuser
