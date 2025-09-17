#!/usr/bin/env python3
"""
Product Hunt Launch Assistant - Web Interface

This script starts the web application for the Product Hunt Launch Assistant.
It provides both a web interface and API endpoints.
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

def check_environment():
    """Check if .env file exists and load environment variables."""
    env_file = project_root / ".env"
    if not env_file.exists():
        print("❌ .env file not found!")
        print("Please copy .env.example to .env and add your credentials")
        return False
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv(env_file)
        print("✅ AWS credentials loaded from .env")
        print(f"Region: {os.getenv('AWS_DEFAULT_REGION', 'us-west-2')}")
        return True
    except ImportError:
        print("❌ python-dotenv not installed. Please run: pip install python-dotenv")
        return False
    except Exception as e:
        print(f"❌ Error loading environment: {e}")
        return False

def main():
    """Main function to run the Product Hunt launch assistant web app."""
    print("🚀 Starting Product Hunt Launch Assistant Web App")
    print("=" * 50)
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    try:
        import uvicorn
        from api.main import app
        
        print("📱 Web Interface: http://localhost:8000")
        print("📚 API Docs: http://localhost:8000/docs")
        print("🔧 Admin Panel: http://localhost:8000/redoc")
        print("=" * 50)
        print("Press Ctrl+C to stop the server")
        print()

        uvicorn.run(
            "api.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info"
        )

    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("📦 Please install requirements: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to start web app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
