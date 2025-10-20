"""
populate_mock_data.py - Populate Database with Mock Data

This script populates the database with the same mock users
we defined in the mobile app for testing purposes.
"""

import os
import sys
from sqlalchemy.orm import Session
from dotenv import load_dotenv

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.connection import SessionLocal, init_database
from models.user import User

# Load environment variables
load_dotenv()

# Mock data - same as in mobile app
MOCK_USERS = [
    {
        "id": "1",
        "name": "Alex",
        "age": 24,
        "bio": "🎨 Artist | 🏃 Runner | Coffee enthusiast",
        "photos": ["https://picsum.photos/400/600?random=1"],
        "location": "New York, NY",
        "interests": ["Art", "Running", "Coffee"]
    },
    {
        "id": "2",
        "name": "Sam",
        "age": 26,
        "bio": "🎸 Musician | 🌮 Foodie | Dog lover 🐕",
        "photos": ["https://picsum.photos/400/600?random=2"],
        "location": "Brooklyn, NY",
        "interests": ["Music", "Food", "Dogs"]
    },
    {
        "id": "3",
        "name": "Jordan",
        "age": 23,
        "bio": "📚 Bookworm | 🏔️ Hiking | Netflix binger",
        "photos": ["https://picsum.photos/400/600?random=3"],
        "location": "Manhattan, NY",
        "interests": ["Reading", "Hiking", "Movies"]
    },
    {
        "id": "4",
        "name": "Taylor",
        "age": 25,
        "bio": "💻 Developer | 🎮 Gamer | Pizza connoisseur",
        "photos": ["https://picsum.photos/400/600?random=4"],
        "location": "Queens, NY",
        "interests": ["Coding", "Gaming", "Pizza"]
    },
    {
        "id": "5",
        "name": "Casey",
        "age": 27,
        "bio": "✈️ Travel addict | 📸 Photography | Yoga enthusiast",
        "photos": ["https://picsum.photos/400/600?random=5"],
        "location": "Manhattan, NY",
        "interests": ["Travel", "Photography", "Yoga"]
    },
    # Add more users for testing
    {
        "id": "6",
        "name": "Morgan",
        "age": 22,
        "bio": "🎵 DJ | 🌙 Night owl | Fitness junkie",
        "photos": ["https://picsum.photos/400/600?random=6"],
        "location": "Brooklyn, NY",
        "interests": ["Music", "Fitness", "Nightlife"]
    },
    {
        "id": "7",
        "name": "Riley",
        "age": 28,
        "bio": "🍳 Chef | 🍷 Wine lover | Cat parent 🐱",
        "photos": ["https://picsum.photos/400/600?random=7"],
        "location": "Manhattan, NY",
        "interests": ["Cooking", "Wine", "Cats"]
    },
    {
        "id": "8",
        "name": "Avery",
        "age": 24,
        "bio": "🏄‍♀️ Surfer | 🌱 Vegan | Beach bum",
        "photos": ["https://picsum.photos/400/600?random=8"],
        "location": "Queens, NY",
        "interests": ["Surfing", "Vegan", "Beach"]
    }
]

def populate_database():
    """Populate the database with mock users"""
    print("🚀 Initializing database connection...")
    init_database()
    
    print("📊 Populating database with mock users...")
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Check if users already exist
        existing_count = db.query(User).count()
        if existing_count > 0:
            print(f"📋 Found {existing_count} existing users in database")
            response = input("Clear existing users and add fresh data? (y/N): ")
            if response.lower() == 'y':
                print("🗑️  Clearing existing users...")
                db.query(User).delete()
                db.commit()
            else:
                print("ℹ️  Keeping existing users, adding new ones...")
        
        # Add mock users
        added_count = 0
        for user_data in MOCK_USERS:
            # Check if user already exists
            existing_user = db.query(User).filter(User.id == user_data['id']).first()
            if not existing_user:
                user = User(**user_data)
                db.add(user)
                print(f"✅ Added user: {user_data['name']}")
                added_count += 1
            else:
                print(f"ℹ️  User already exists: {user_data['name']}")
        
        # Commit all changes
        db.commit()
        print(f"🎉 Successfully added {added_count} new users to the database!")
        
        # Verify the data
        user_count = db.query(User).count()
        print(f"📈 Total users in database: {user_count}")
        
        # Show sample users
        sample_users = db.query(User).limit(3).all()
        print("\n📋 Sample users:")
        for user in sample_users:
            print(f"  - {user.name} ({user.age}) from {user.location}")
        
    except Exception as e:
        print(f"❌ Error populating database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def main():
    """Main function"""
    print("🐯 TigerRizz Database Population Script")
    print("=" * 50)
    
    # Check if we're using the right database
    database_url = os.getenv("DATABASE_URL", "sqlite:///./tigerrizz.db")
    print(f"Database: {database_url}")
    
    # Ask for confirmation
    response = input("\nProceed with populating the database? (y/N): ")
    if response.lower() != 'y':
        print("❌ Operation cancelled.")
        return
    
    try:
        populate_database()
        print("\n✅ Database population completed successfully!")
        print("\n🚀 You can now start the FastAPI server with:")
        print("   python main.py")
        print("\n📖 API Documentation will be available at:")
        print("   http://localhost:8000/docs")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
