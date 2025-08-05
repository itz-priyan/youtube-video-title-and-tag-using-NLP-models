#!/usr/bin/env python3
"""
Test script for YouTube Title & Tag Generator
Verifies all functionality and models are working correctly.
"""

import sys
import os
import importlib

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    required_packages = [
        'streamlit',
        'openai', 
        'transformers',
        'torch',
        'spacy',
        'yake',
        'rake_nltk',
        'nltk',
        'pyperclip',
        'dotenv'
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please run: pip install -r requirements.txt")
        return False
    
    print("✅ All packages imported successfully")
    return True

def test_spacy_model():
    """Test if spaCy model is available"""
    print("\n🔍 Testing spaCy model...")
    
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        print("✅ spaCy model loaded successfully")
        
        # Test basic functionality
        doc = nlp("This is a test sentence.")
        print(f"✅ spaCy processing test: {len(doc)} tokens")
        return True
        
    except OSError:
        print("❌ spaCy model not found")
        print("Please run: python -m spacy download en_core_web_sm")
        return False
    except Exception as e:
        print(f"❌ spaCy error: {e}")
        return False

def test_nltk_data():
    """Test if NLTK data is available"""
    print("\n🔍 Testing NLTK data...")
    
    try:
        import nltk
        from nltk.corpus import stopwords
        
        # Test if stopwords are available
        stop_words = stopwords.words('english')
        print(f"✅ NLTK stopwords loaded: {len(stop_words)} words")
        
        # Test if punkt tokenizer is available
        nltk.data.find('tokenizers/punkt')
        print("✅ NLTK punkt tokenizer available")
        
        return True
        
    except LookupError as e:
        print(f"❌ NLTK data missing: {e}")
        print("Please run: python -c \"import nltk; nltk.download('punkt'); nltk.download('stopwords')\"")
        return False
    except Exception as e:
        print(f"❌ NLTK error: {e}")
        return False

def test_transformers():
    """Test if transformers models can be loaded"""
    print("\n🔍 Testing transformers...")
    
    try:
        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
        
        # Test T5 model loading (this will download if not available)
        print("🔄 Loading T5 model (this may take a moment)...")
        tokenizer = AutoTokenizer.from_pretrained("t5-base")
        model = AutoModelForSeq2SeqLM.from_pretrained("t5-base")
        print("✅ T5 model loaded successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Transformers error: {e}")
        print("Please check your internet connection and try again")
        return False

def test_yake():
    """Test YAKE keyword extraction"""
    print("\n🔍 Testing YAKE...")
    
    try:
        import yake
        
        # Initialize YAKE extractor
        kw_extractor = yake.KeywordExtractor(
            lan="en", 
            n=1, 
            dedupLim=0.9, 
            top=5
        )
        
        # Test extraction
        text = "This is a test sentence for keyword extraction."
        keywords = kw_extractor.extract_keywords(text)
        print(f"✅ YAKE extracted {len(keywords)} keywords")
        
        return True
        
    except Exception as e:
        print(f"❌ YAKE error: {e}")
        return False

def test_rake():
    """Test RAKE keyword extraction"""
    print("\n🔍 Testing RAKE...")
    
    try:
        from rake_nltk import Rake
        
        # Initialize RAKE
        rake = Rake()
        
        # Test extraction
        text = "This is a test sentence for keyword extraction."
        rake.extract_keywords_from_text(text)
        keywords = rake.get_ranked_phrases()
        print(f"✅ RAKE extracted {len(keywords)} keywords")
        
        return True
        
    except Exception as e:
        print(f"❌ RAKE error: {e}")
        return False

def test_openai_config():
    """Test OpenAI configuration"""
    print("\n🔍 Testing OpenAI configuration...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key and api_key != "your_openai_api_key_here":
            print("✅ OpenAI API key configured")
            return True
        else:
            print("⚠️  OpenAI API key not configured")
            print("This is optional - T5 model will be used instead")
            return True
            
    except Exception as e:
        print(f"❌ OpenAI config error: {e}")
        return False

def test_app_import():
    """Test if the main app can be imported"""
    print("\n🔍 Testing app import...")
    
    try:
        # Import the main app module
        import app
        print("✅ App module imported successfully")
        return True
        
    except Exception as e:
        print(f"❌ App import error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 YouTube Title & Tag Generator - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Package Imports", test_imports),
        ("spaCy Model", test_spacy_model),
        ("NLTK Data", test_nltk_data),
        ("Transformers", test_transformers),
        ("YAKE", test_yake),
        ("RAKE", test_rake),
        ("OpenAI Config", test_openai_config),
        ("App Import", test_app_import)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} failed")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\n🚀 To start the application:")
        print("   streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above before running the application.")
        print("\n💡 Common fixes:")
        print("   pip install -r requirements.txt")
        print("   python -m spacy download en_core_web_sm")
        print("   python -c \"import nltk; nltk.download('punkt'); nltk.download('stopwords')\"")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 