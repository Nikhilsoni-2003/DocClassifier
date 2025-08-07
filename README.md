# Document Classifier

A Flask web application that uses OCR and AI to classify documents and extract important information from PDF files.

## Features

- 📄 PDF document upload and processing
- 🔍 OCR text extraction using Tesseract
- 🤖 AI-powered document classification using OpenAI GPT-4
- 📊 Automatic field extraction based on document type
- 💾 CSV export of extracted data
- 🎨 Modern, responsive web interface
- 🔒 Secure file handling with validation

## Supported Document Types

- Invoices
- Resumes/CVs
- ID Cards
- Receipts
- Contracts
- And more (AI-determined)

## Prerequisites

### System Requirements
- Python 3.7+
- Tesseract OCR engine
- Poppler (for PDF processing)

### Windows Setup
1. Install Tesseract OCR:
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Add to PATH environment variable

2. Install Poppler:
   - Download from: https://github.com/oschwartz10612/poppler-windows/releases
   - Extract to a folder and add to PATH

### macOS Setup
```bash
brew install tesseract
brew install poppler
```

### Linux Setup
```bash
sudo apt-get install tesseract-ocr
sudo apt-get install poppler-utils
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd DocClassifier
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create a .env file
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
echo "SECRET_KEY=your_secret_key_here" >> .env
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key (required) | None |
| `SECRET_KEY` | Flask secret key | Auto-generated |
| `OPENAI_MODEL` | OpenAI model to use | gpt-4 |
| `OPENAI_TEMPERATURE` | AI response randomness | 0.2 |
| `UPLOAD_FOLDER` | Folder for temporary uploads | uploads |
| `TESSERACT_CMD` | Tesseract command path | tesseract |
| `LOG_LEVEL` | Logging level | INFO |

## Usage

1. Start the application:
```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000`

3. Upload a PDF document and wait for analysis

4. View the classification results and download the CSV report

## API Endpoints

- `GET /` - Main upload page
- `POST /` - File upload and processing endpoint

## Security Features

- ✅ File type validation (PDF only)
- ✅ File size limits (16MB max)
- ✅ Secure filename handling
- ✅ Automatic file cleanup
- ✅ Environment variable configuration
- ✅ Input validation and sanitization

## Error Handling

The application includes comprehensive error handling for:
- Invalid file types
- File upload failures
- OCR processing errors
- OpenAI API errors
- JSON parsing errors
- File system errors

## Troubleshooting

### Common Issues

1. **Tesseract not found**
   - Ensure Tesseract is installed and in PATH
   - Set `TESSERACT_CMD` environment variable if needed

2. **PDF processing fails**
   - Ensure Poppler is installed and in PATH
   - Check PDF file integrity

3. **OpenAI API errors**
   - Verify API key is correct and has sufficient credits
   - Check internet connectivity

4. **File upload issues**
   - Ensure file is PDF format
   - Check file size (max 16MB)
   - Verify uploads folder has write permissions

### Debug Mode

Run with debug mode for detailed error messages:
```bash
export FLASK_ENV=development
python app.py
```

## Development

### Project Structure
```
DocClassifier/
├── app.py              # Main Flask application
├── config.py           # Configuration management
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── templates/         # HTML templates
│   ├── index.html     # Upload page
│   └── result.html    # Results page
└── uploads/           # Temporary file storage
```

### Adding New Features

1. Document the feature in this README
2. Add appropriate error handling
3. Update requirements.txt if needed
4. Test with various document types

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review error logs
3. Create an issue with detailed information 