"""
database/supabase_client.py - Supabase Client Integration

This file handles Supabase client initialization and operations.
Works with the new Supabase key format (sb_publishable_ and sb_secret_).
"""

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")  # Use publishable key for client-side
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")  # Use secret key for server-side

def get_supabase_client() -> Client:
    """Get Supabase client instance"""
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("SUPABASE_URL and SUPABASE_KEY environment variables are required")
    
    # Create Supabase client with the new key format
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    return supabase

def get_supabase_admin_client() -> Client:
    """Get Supabase admin client (with secret key for server operations)"""
    if not SUPABASE_URL or not SUPABASE_SECRET_KEY:
        raise ValueError("SUPABASE_URL and SUPABASE_SECRET_KEY environment variables are required")
    
    # Create admin client with secret key
    supabase_admin: Client = create_client(SUPABASE_URL, SUPABASE_SECRET_KEY)
    return supabase_admin

# Test function to verify Supabase connection
def test_supabase_connection():
    """Test Supabase connection"""
    try:
        print("🔗 Testing Supabase connection...")
        
        # Test regular client
        supabase = get_supabase_client()
        print("✅ Supabase client created successfully")
        
        # Test admin client
        supabase_admin = get_supabase_admin_client()
        print("✅ Supabase admin client created successfully")
        
        # Test a simple query
        result = supabase.table('users').select('count', count='exact').execute()
        print(f"📊 Users table accessible: {result.count} rows")
        
        return True
        
    except Exception as e:
        print(f"❌ Supabase connection test failed: {e}")
        return False

if __name__ == "__main__":
    test_supabase_connection()

