"""
Check all users in the database.
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from users.models import User

def check_users():
    """List all users in the database."""
    
    users = User.objects.all()
    
    if not users:
        print("No users found in database!")
        return
    
    print(f"Found {len(users)} user(s):\n")
    
    for user in users:
        print(f"Email: {user.email}")
        print(f"Username: {user.username}")
        print(f"First Name: {user.first_name}")
        print(f"Last Name: {user.last_name}")
        print(f"User ID: {user.user_id}")
        print(f"Has password hash: {bool(user.password_hash)}")
        print("-" * 50)

if __name__ == "__main__":
    check_users()
