"""
start.py - Simple script to start the FastAPI server

This script makes it easy to start the development server.
"""

import subprocess
import sys
import os

def start_server():
    """Start the FastAPI development server"""
    print("🐯 Starting TigerRizz API Server...")
    print("=" * 50)
    
    try:
        # Start uvicorn server
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    start_server()
