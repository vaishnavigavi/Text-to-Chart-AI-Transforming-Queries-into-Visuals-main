#!/usr/bin/env python3
"""
Setup script for Text-to-Chart AI project
This script helps you get started with the project quickly.
"""

import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description}: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    print("🚀 Setting up Text-to-Chart AI project...")
    print("=" * 50)
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("📦 Creating virtual environment...")
        if not run_command('python3 -m venv venv', 'Virtual environment creation'):
            return False
    else:
        print("✅ Virtual environment already exists")
    
    # Install dependencies
    print("\n📚 Installing dependencies...")
    if not run_command('source venv/bin/activate && pip install -r requirements.txt', 'Dependency installation'):
        return False
    
    # Set up database
    print("\n🗄️ Setting up database...")
    if not run_command('source venv/bin/activate && python setup_database.py', 'Database setup'):
        return False
    
    # Check if config file exists
    if not os.path.exists('config.py'):
        print("\n⚙️ Creating configuration file...")
        try:
            with open('config.py', 'w') as f:
                f.write("""# Configuration file for Text-to-Chart AI
# Replace 'Your_API_Key_Here' with your actual Google Gemini API key

GOOGLE_API_KEY = 'Your_API_Key_Here'
DATABASE_PATH = 'Job_Postings.db'
""")
            print("✅ Configuration file created!")
            print("⚠️  Please edit config.py and add your Google Gemini API key")
        except Exception as e:
            print(f"❌ Error creating config file: {e}")
            return False
    else:
        print("✅ Configuration file already exists")
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit config.py and add your Google Gemini API key")
    print("2. Run the application with: source venv/bin/activate && streamlit run sql_db.py")
    print("3. Open your browser to the URL shown in the terminal")
    print("\n💡 Get your API key from: https://makersuite.google.com/app/apikey")

if __name__ == "__main__":
    main()
