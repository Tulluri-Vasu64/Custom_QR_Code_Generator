# Custom QR Code Generator & Encoder Tool

A Flask web application to generate customized QR codes from text and URLs, choose colors and error-correction levels, and download PNG images.

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell)
```powershell
cd Custom_QR_Code_Generator
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/ in your browser.

## Project structure
- `app.py` — Flask routes and form handling
- `utils/qr_generator.py` — QR creation logic
- `templates/` — HTML pages
- `static/css/` — styles
- `static/js/` — frontend validation
- `static/generated_qr/` — generated PNG files
