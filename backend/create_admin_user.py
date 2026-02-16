"""
Create an admin user for testing.
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from users.models import User
from django.contrib.auth.hashers import make_password

def create_admin_user():
    """Create a test admin user."""
    
    email = "admin@carshop.com"
    username = "admin"
    password = "admin123"
    
    # Check if user already exists
    if User.objects.filter(email=email).exists():
        print(f"User with email {email} already exists!")
        existing_user = User.objects.filter(email=email).first()
        print(f"\nExisting Admin Login Details:")
        print(f"Email: {email}")
        print(f"Username: {existing_user.username}")
        print(f"Password: admin123 (if not changed)")
        return
    
    # Create admin user
    user = User.objects.create(
        email=email,
        username=username,
        password_hash=make_password(password),
        first_name="Admin",
        last_name="User"
    )
    
    print("✅ Admin user created successfully!")
    print(f"\nAdmin Login Details:")
    print(f"Email: {email}")
    print(f"Username: {username}")
    print(f"Password: {password}")
    print(f"\nYou can now login at: http://localhost:3000/login")

if __name__ == "__main__":
    create_admin_user()
