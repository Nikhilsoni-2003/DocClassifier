from flask import Flask, request, render_template, flash, redirect, url_for
import os
import openai
from pdf2image import convert_from_path
import pytesseract
import json
import pandas as pd
from werkzeug.utils import secure_filename
import logging

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # If python-dotenv is not installed, continue without it
    pass

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {'pdf'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'pdf'

# Get API key from environment variable
openai.api_key = os.environ.get('OPENAI_API_KEY')

def extract_text_from_pdf(pdf_path):
    try:
        # Set your actual Poppler bin path here
        poppler_path = r"C:\poppler-24.08.0\Library\bin"
        pages = convert_from_path(pdf_path, poppler_path=poppler_path)
        full_text = ""
        for page in pages:
            text = pytesseract.image_to_string(page)
            full_text += text + "\n"
        return full_text
    except Exception as e:
        logger.error(f"Error extracting text from PDF: {e}")
        raise

def classify_and_extract(text):
    try:
        if not openai.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
            
        prompt = f"""
You are a document classifier and extractor. Given this document content:

{text}

1. What type of document is this? (e.g. Invoice, Resume, ID Card, Receipt)
2. Extract important fields based on the type.
Return output in JSON format.
"""

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error calling OpenAI API: {e}")
        raise

def save_to_csv(json_str, filename="report.csv"):
    try:
        # Try to parse JSON, handle potential formatting issues
        if isinstance(json_str, str):
            # Clean up the response if it's not pure JSON
            json_str = json_str.strip()
            if json_str.startswith('```json'):
                json_str = json_str[7:]
            if json_str.endswith('```'):
                json_str = json_str[:-3]
            json_str = json_str.strip()
        
        data = json.loads(json_str)
        df = pd.json_normalize(data)
        df.to_csv(filename, index=False)
        return True
    except json.JSONDecodeError as e:
        logger.error(f"Error parsing JSON response: {e}")
        logger.error(f"Response content: {json_str}")
        return False
    except Exception as e:
        logger.error(f"Error saving to CSV: {e}")
        return False

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Check if file was uploaded
        if 'file' not in request.files:
            flash('No file selected')
            return redirect(request.url)
        
        file = request.files['file']
        
        # Check if file was selected
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        
        # Check file type
        if not allowed_file(file.filename):
            flash('Only PDF files are allowed')
            return redirect(request.url)
        
        try:
            # Save file securely
            filename = secure_filename(file.filename)
            path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(path)
            
            # Extract text from PDF
            text = extract_text_from_pdf(path)
            
            if not text.strip():
                flash('No text could be extracted from the PDF')
                return redirect(request.url)
            
            # Classify and extract information
            result = classify_and_extract(text)
            
            # Save to CSV
            csv_saved = save_to_csv(result)
            
            # Clean up uploaded file
            try:
                os.remove(path)
            except:
                pass
            
            return render_template("result.html", result=result, csv_saved=csv_saved)
            
        except Exception as e:
            logger.error(f"Error processing file: {e}")
            flash(f'Error processing file: {str(e)}')
            return redirect(request.url)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
