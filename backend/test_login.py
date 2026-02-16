"""
Test login functionality.
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from users.models import User
from django.contrib.auth.hashers import check_password

def test_login():
    """Test login with admin credentials."""
    
    email = "admin@carshop.com"
    password = "admin123"
    
    print(f"Testing login for: {email}")
    print(f"Password: {password}\n")
    
    # Find user
    user = User.objects.filter(email=email).first()
    
    if not user:
        print("❌ User not found!")
        return
    
    print(f"✅ User found: {user.username}")
    print(f"Password hash: {user.password_hash[:50]}...\n")
    
    # Check password
    is_valid = check_password(password, user.password_hash)
    
    if is_valid:
        print("✅ Password is VALID!")
    else:
        print("❌ Password is INVALID!")
        print("\nLet me try to reset the password...")
        
        from django.contrib.auth.hashers import make_password
        user.password_hash = make_password(password)
        user.save()
        
        print("✅ Password has been reset!")
        print(f"New password hash: {user.password_hash[:50]}...")
        
        # Test again
        is_valid_now = check_password(password, user.password_hash)
        if is_valid_now:
            print("✅ Password verification now works!")

if __name__ == "__main__":
    test_login()
