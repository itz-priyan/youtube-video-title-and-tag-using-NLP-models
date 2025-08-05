#!/usr/bin/env python3
"""
Setup script for YouTube Title & Tag Generator
Automates the installation process and downloads required models.
"""

import subprocess
import sys
import os
import shutil

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version {sys.version.split()[0]} is compatible")
    return True

def install_requirements():
    """Install required packages"""
    return run_command("pip install -r requirements.txt", "Installing requirements")

def download_spacy_model():
    """Download spaCy English model"""
    return run_command("python -m spacy download en_core_web_sm", "Downloading spaCy model")

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = ".env"
    if not os.path.exists(env_file):
        print("📝 Creating .env file...")
        try:
            shutil.copy("env_example.txt", env_file)
            print("✅ .env file created successfully")
            print("⚠️  Please edit .env file and add your OpenAI API key")
            return True
        except FileNotFoundError:
            print("❌ env_example.txt not found")
            return False
    else:
        print("✅ .env file already exists")
        return True

def main():
    """Main setup function"""
    print("🚀 Setting up YouTube Title & Tag Generator...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("❌ Failed to install requirements. Please check your internet connection and try again.")
        sys.exit(1)
    
    # Download spaCy model
    if not download_spacy_model():
        print("❌ Failed to download spaCy model. Please run manually: python -m spacy download en_core_web_sm")
    
    # Create .env file
    create_env_file()
    
    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Run the application: streamlit run app.py")
    print("3. Open your browser to http://localhost:8501")
    print("\n🎥 Happy YouTube content creation!")

if __name__ == "__main__":
    main() 