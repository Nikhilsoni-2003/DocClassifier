#!/usr/bin/env python3
"""
Debug script for Document Classifier application.
This script helps identify and fix common issues.
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check Python version."""
    print("🐍 Python Version Check")
    print(f"   Version: {sys.version}")
    if sys.version_info >= (3, 7):
        print("   ✅ Python version is compatible")
        return True
    else:
        print("   ❌ Python 3.7+ required")
        return False

def check_tesseract():
    """Check if Tesseract is installed and accessible."""
    print("\n🔍 Tesseract OCR Check")
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            print(f"   ✅ Tesseract found: {version}")
            return True
        else:
            print("   ❌ Tesseract not working properly")
            return False
    except FileNotFoundError:
        print("   ❌ Tesseract not found in PATH")
        print("   📥 Download from: https://github.com/UB-Mannheim/tesseract/wiki")
        return False
    except subprocess.TimeoutExpired:
        print("   ❌ Tesseract command timed out")
        return False

def check_poppler():
    """Check if Poppler is installed and accessible."""
    print("\n📄 Poppler Check")
    try:
        result = subprocess.run(['pdftoppm', '-h'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("   ✅ Poppler found")
            return True
        else:
            print("   ❌ Poppler not working properly")
            return False
    except FileNotFoundError:
        print("   ❌ Poppler not found in PATH")
        print("   📥 Download from: https://github.com/oschwartz10612/poppler-windows/releases")
        return False
    except subprocess.TimeoutExpired:
        print("   ❌ Poppler command timed out")
        return False

def check_environment():
    """Check environment variables."""
    print("\n🔧 Environment Check")
    
    api_key = os.environ.get('OPENAI_API_KEY')
    if api_key:
        print("   ✅ OpenAI API key is set")
        if api_key.startswith('sk-'):
            print("   ✅ API key format looks correct")
        else:
            print("   ⚠️  API key format may be incorrect")
    else:
        print("   ❌ OpenAI API key not set")
        print("   💡 Set OPENAI_API_KEY environment variable")
    
    return api_key is not None

def check_directories():
    """Check if required directories exist."""
    print("\n📁 Directory Check")
    
    uploads_dir = "uploads"
    if os.path.exists(uploads_dir):
        print(f"   ✅ {uploads_dir} directory exists")
        if os.access(uploads_dir, os.W_OK):
            print("   ✅ Directory is writable")
        else:
            print("   ❌ Directory is not writable")
            return False
    else:
        print(f"   ⚠️  {uploads_dir} directory does not exist (will be created)")
    
    return True

def check_network():
    """Check network connectivity."""
    print("\n🌐 Network Check")
    try:
        import urllib.request
        urllib.request.urlopen('https://api.openai.com', timeout=5)
        print("   ✅ Can reach OpenAI API")
        return True
    except Exception as e:
        print(f"   ❌ Cannot reach OpenAI API: {e}")
        return False

def suggest_fixes():
    """Suggest fixes for common issues."""
    print("\n🔧 Common Fixes")
    print("=" * 50)
    
    print("\n1. If Tesseract is not found:")
    print("   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
    print("   - Add to PATH environment variable")
    print("   - Or set TESSERACT_CMD environment variable")
    
    print("\n2. If Poppler is not found:")
    print("   - Windows: Download from https://github.com/oschwartz10612/poppler-windows/releases")
    print("   - Extract to a folder and add to PATH")
    
    print("\n3. If OpenAI API key is not set:")
    print("   - Get API key from https://platform.openai.com/api-keys")
    print("   - Set environment variable: set OPENAI_API_KEY=your_key")
    print("   - Or create .env file with: OPENAI_API_KEY=your_key")
    
    print("\n4. If dependencies are missing:")
    print("   - Run: pip install -r requirements.txt")
    
    print("\n5. If permission errors:")
    print("   - Run as administrator")
    print("   - Check folder permissions")

def main():
    """Run all checks."""
    print("🔍 Document Classifier Debug Tool")
    print("=" * 50)
    
    checks = [
        check_python_version,
        check_tesseract,
        check_poppler,
        check_environment,
        check_directories,
        check_network
    ]
    
    passed = 0
    total = len(checks)
    
    for check in checks:
        try:
            if check():
                passed += 1
        except Exception as e:
            print(f"   ❌ Check failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"Results: {passed}/{total} checks passed")
    
    if passed == total:
        print("🎉 All checks passed! Your system is ready.")
        print("\nTo start the application:")
        print("   python app.py")
    else:
        print("⚠️  Some checks failed. See suggestions below.")
        suggest_fixes()
    
    return passed == total

if __name__ == "__main__":
    success = main()
    input("\nPress Enter to exit...")
    sys.exit(0 if success else 1) 