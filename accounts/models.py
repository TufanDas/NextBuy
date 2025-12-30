from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin


class MyAccountManager(BaseUserManager):
    """
    Custom manager for the Account model.
    This overrides the default Django user manager to use email instead of username
    as the primary login field.
    """

    # Create a regular user
    def create_user(self, first_name, last_name, username, email, password=None):
        """
        Creates and returns a standard user.
        - first_name, last_name, username, email are required.
        - password is optional (but should usually be provided).
        """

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
        )

        # Grant elevated permissions
        user.is_admin = True
        user.is_active = True
        user.is_staff = True      
        user.is_superadmin = True

        # Save and return the superuser
        user.save(using=self._db)
        return user
    

# We are creating a custom user model by extending AbstractBaseUser.
# This gives us control over how we define user fields and authentication logic.

class Account(AbstractBaseUser,PermissionsMixin):
    # Basic user profile information
    first_name   = models.CharField(max_length=30, blank=True)   # Stores user's first name (optional)
    last_name    = models.CharField(max_length=30, blank=True)   # Stores user's last name (optional)
    username     = models.CharField(max_length=30, blank=True)   # Custom username field (optional since email is login ID)
    email = models.EmailField(max_length=100, unique=True)# Using email as the unique identifier for login
    phone_number = models.CharField(max_length=30, blank=True)   # Phone number for contact (not required by default)

    # Required fields for Django’s authentication system
    date_joined  = models.DateTimeField(auto_now_add=True)  # Automatically set when account is created
    last_login = models.DateTimeField(auto_now=True)
  # Typo here -> should be 'last_login'
                                                           # This tracks the last login time (Django already provides it via AbstractBaseUser)
    
    # Permissions and status fields
    is_admin      = models.BooleanField(default=False)  # Determines if the user is an admin (staff-like privileges)
    is_active = models.BooleanField(default=True)  # Determines if the account is active (inactive accounts cannot log in)
    is_superadmin = models.BooleanField(default=False)  # Superuser flag for highest level privileges
    is_staff = models.BooleanField(default=True)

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
        """
        Returns True if the user has a specific permission.
        Here, we are simplifying by allowing admins to have all permissions.
        """
        return self.is_admin
    
    def has_module_perms(self, app_label):
        """
        Returns True if the user has permissions to view the app `app_label`.
        For simplicity, all users have access to all apps in this implementation.
        """
        return True