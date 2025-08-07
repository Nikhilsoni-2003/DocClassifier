#!/usr/bin/env python3
"""
Test script for Document Classifier application.
This script tests the basic functionality without requiring a full Flask server.
"""

import os
import sys
import json
import tempfile
from unittest.mock import Mock, patch

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    try:
        import flask
        import openai
        import pandas
        import pytesseract
        import pdf2image
        from PIL import Image
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_configuration():
    """Test configuration loading."""
    print("\nTesting configuration...")
    try:
        from config import Config
        config = Config()
        print(f"✅ Configuration loaded successfully")
        print(f"   - Upload folder: {config.UPLOAD_FOLDER}")
        print(f"   - Allowed extensions: {config.ALLOWED_EXTENSIONS}")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_file_validation():
    """Test file validation function."""
    print("\nTesting file validation...")
    try:
        from app import allowed_file
        
        # Test valid files
        assert allowed_file("document.pdf") == True
        assert allowed_file("test.PDF") == True
        
        # Test invalid files
        assert allowed_file("document.txt") == False
        assert allowed_file("image.jpg") == False
        assert allowed_file("document") == False
        
        print("✅ File validation working correctly")
        return True
    except Exception as e:
        print(f"❌ File validation error: {e}")
        return False

def test_json_parsing():
    """Test JSON parsing functionality."""
    print("\nTesting JSON parsing...")
    try:
        from app import save_to_csv
        
        # Test valid JSON
        valid_json = '{"document_type": "Invoice", "amount": "100.00"}'
        result = save_to_csv(valid_json, "test_output.csv")
        assert result == True
        
        # Test JSON with markdown formatting
        formatted_json = '```json\n{"document_type": "Receipt", "amount": "50.00"}\n```'
        result = save_to_csv(formatted_json, "test_output2.csv")
        assert result == True
        
        # Test invalid JSON
        invalid_json = '{"document_type": "Invoice", "amount": "100.00"'  # Missing closing brace
        result = save_to_csv(invalid_json, "test_output3.csv")
        assert result == False
        
        print("✅ JSON parsing working correctly")
        return True
    except Exception as e:
        print(f"❌ JSON parsing error: {e}")
        return False

def test_environment_setup():
    """Test environment setup."""
    print("\nTesting environment setup...")
    
    # Check if OpenAI API key is set
    api_key = os.environ.get('OPENAI_API_KEY')
    if api_key:
        print("✅ OpenAI API key is set")
    else:
        print("⚠️  OpenAI API key not set (set OPENAI_API_KEY environment variable)")
    
    # Check if uploads directory exists
    if os.path.exists('uploads'):
        print("✅ Uploads directory exists")
    else:
        print("⚠️  Uploads directory does not exist (will be created on first run)")
    
    return True

def test_dependencies():
    """Test if all required dependencies are installed."""
    print("\nTesting dependencies...")
    
    required_packages = [
        'flask', 'openai', 'pandas', 'pytesseract', 
        'pdf2image', 'PIL', 'werkzeug'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies installed")
        return True

def main():
    """Run all tests."""
    print("🧪 Document Classifier Test Suite")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_configuration,
        test_file_validation,
        test_json_parsing,
        test_environment_setup,
        test_dependencies
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
    
    print("\n" + "=" * 40)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application should work correctly.")
        print("\nTo run the application:")
        print("1. Set your OpenAI API key: export OPENAI_API_KEY=your_key")
        print("2. Run: python app.py")
        print("3. Open: http://localhost:5000")
    else:
        print("⚠️  Some tests failed. Please fix the issues before running the application.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 