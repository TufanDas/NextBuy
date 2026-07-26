from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)


class MyAccountManager(BaseUserManager):

    # Create a regular user
    def create_user(self, first_name, last_name, username, email, password=None, role=None):
        
        if role is None:
            role = self.model.Role.CUSTOMER
            
        # Validation: ensure email is provided
        if not email:
            raise ValueError('User must have an email address.')

        # Validation: ensure username is provided
        if not username:
            raise ValueError('User must have a username.')

        # Create the user instance (self.model refers to the Account model)
        user = self.model(
            first_name = first_name,
            last_name = last_name,
            email = self.normalize_email(email),  # Normalizes email to lowercase
            username = username,
            role=role,
        )

        # Hash and set the password (never store raw passwords)
        user.set_password(password)

        # Save to the database (using the manager's db)
        user.save(using=self._db)
        return user
    

    # Create a superuser (admin)
    def create_superuser(self, first_name, last_name, username, email, password):
        
        """
        Creates and returns a superuser with full permissions.
        - Calls create_user() but sets admin/staff flags to True.
        """
        # Reuse create_user for consistency
        user = self.create_user(
            email = self.normalize_email(email),
            username = username,
            password = password,
            first_name = first_name,
            last_name = last_name,
            role = self.model.Role.ADMIN
        )

        # Grant elevated permissions
        user.is_active = True
        user.is_staff = True
        user.is_superuser = True

        # creating the superuser profile for the customer role
        profile = UserProfile()
        profile.user_id = user.id
        profile.profile_picture = 'default/default-user.png'
        profile.save()
        
        # Save and return the superuser
        user.save(using=self._db)
        return user
    

# We are creating a custom user model by extending AbstractBaseUser.
# This gives us control over how we define user fields and authentication logic.

class Account(AbstractBaseUser,PermissionsMixin):
    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        SELLER = "SELLER", "Seller"
        STAFF = "STAFF", "Staff"
        ADMIN = "ADMIN", "Admin"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
    )

    # Basic user profile information
    first_name   = models.CharField(max_length=30, blank=True)   # Stores user's first name (optional)
    last_name    = models.CharField(max_length=30, blank=True)   # Stores user's last name (optional)
    username     = models.CharField(max_length=30, blank=True)   # Custom username field (optional since email is login ID)
    email = models.EmailField(max_length=100, unique=True)# Using email as the unique identifier for login
    phone_number = models.CharField(max_length=30, blank=True)   # Phone number for contact (not required by default)

    # Required fields for Django’s authentication system
    date_joined  = models.DateTimeField(auto_now_add=True)  # Automatically set when account is created
    # last_login = models.DateTimeField(auto_now=True)
    
    # Permissions and status fields
    # is_admin      = models.BooleanField(default=False)  # Determines if the user is an admin (staff-like privileges)
    is_active = models.BooleanField(default=True)  # Determines if the account is active (inactive accounts cannot log in)
    # is_superadmin = models.BooleanField(default=False)  # Superuser flag for highest level privileges
    is_staff = models.BooleanField(default=False)
    
    # -----------------Adding more fields for the jwt authentication--------------------------------------
    # is_superuser = models.BooleanField(default=False)  # Overrides individual permissions
    email_verified = models.BooleanField(default=False) # Critical for NextBuy security flow

    # Security & Audit Tracking
    last_password_change = models.DateTimeField(null=True, blank=True)
    last_login_ip = models.GenericIPAddressField(null=True, blank=True) # Automatically validates IPv4/IPv6

    # Media / Assets
    # NOTE: To use ImageField, you must have 'Pillow' installed (pip install Pillow)
    profile_image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True) # Set once when created
    updated_at = models.DateTimeField(auto_now=True)     # Updates automatically on save
    
    
    

    # USERNAME_FIELD tells Django which field will be used for login instead of the default "username".
    USERNAME_FIELD  = 'email'
    
    # REQUIRED_FIELDS are prompted when creating a superuser via createsuperuser.
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    objects = MyAccountManager()

    # This makes it easier to see user info when printed (e.g., in Django admin or shell).
    def __str__(self):
        return self.email
    
    # Permission-related methods for Django’s authentication system
    def has_perm(self, perm=None, obj=None):
        return self.is_superuser or self.role == self.Role.ADMIN
    
    def has_module_perms(self, app_label):
        return True
    
class UserProfile(models.Model):
    user = models.OneToOneField(Account, on_delete=models.CASCADE)
    address_line_1 = models.CharField(blank=True, max_length=100)
    address_line_2 = models.CharField(blank=True, max_length=100)
    profile_picture = models.ImageField(blank=True, upload_to='userprofile')
    city = models.CharField(blank=True, max_length=20)
    state = models.CharField(blank=True, max_length=20)
    country = models.CharField(blank=True, max_length=20)
    
    def __str__(self):
        return self.user.first_name
    
    def full_address(self):
        return f'{self.address_line_1} {self.address_line_2}'