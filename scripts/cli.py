#!/usr/bin/env python3
"""
Product Hunt Launch Assistant - CLI Interface

This script provides a command-line interface for the Product Hunt Launch Assistant.
It replaces the previous main.py and run.sh files for better consistency.
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))
sys.path.append(str(project_root / "src"))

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
    """Main function to run the Product Hunt launch assistant CLI."""
    print("🚀 Product Hunt Launch Assistant")
    print("=" * 40)
    print("Your AI-powered guide to Product Hunt success!")
    print()
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    try:
        from src.agent import ProductHuntLaunchAgent
        agent = ProductHuntLaunchAgent()
        agent.start_interactive_chat()
    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("📦 Please install requirements: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to initialize assistant: {e}")
        print("Please ensure AWS credentials are configured and Claude 3.5 Haiku is enabled in Bedrock.")
        sys.exit(1)

if __name__ == "__main__":
    main()
