#!/usr/bin/env python3
"""
Smart Ambulance Dispatch System - Web Application
Run this file to start the web server
"""

import os
import sys

def main():
    print("🚑 Starting Smart Ambulance Dispatch Web Application...")
    print("📍 The app will automatically detect user location")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("⚠️  Make sure to allow location access when prompted")
    print("-" * 50)
    print("🔐 Demo Login Credentials:")
    print("   Admin: admin / admin123")
    print("   Citizen: citizen1 / pass123")
    print("   Driver: driver1 / pass123")
    print("   Hospital: hospital1 / pass123")
    print("-" * 50)
    
    # Import and run the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f"Error starting application: {e}")
        print("Make sure all required packages are installed:")
        print("pip install flask pandas scikit-learn geopy numpy")

if __name__ == "__main__":
    main()