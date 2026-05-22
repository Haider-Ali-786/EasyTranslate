# EasyTranslate -  Language Translation Tool

A modern, responsive, and beginner-friendly AI-powered translation tool built with Flask (Python) and Vanilla JavaScript. 

![Project Overview](https://via.placeholder.com/800x400?text=EasyTranslate+Screenshot) 

![Pic 1](image.png)

![Pic 2](image-1.png)


## Features

- **Multi-Language Translation**: Powered by the reliable `deep-translator` library (defaults to Google Translate).
- **Auto-Detection**: Automatically detects the source language.
- **Voice Input**: Speech-to-text integration using the browser's Web Speech API.
- **Text-to-Speech**: Listen to translations using the browser's SpeechSynthesis API.
- **Translation History**: Automatically saves your recent translations to LocalStorage.
- **Dark Mode**: Sleek dark and light mode themes.
- **Responsive UI**: Premium, glassmorphism-inspired design that works beautifully on mobile and desktop.

## Technologies Used

- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript
- **Backend**: Python, Flask, Flask-CORS
- **Translation Library**: `deep-translator`
- **Icons**: FontAwesome 6
- **Fonts**: Google Fonts (Inter)

## Installation Guide

Follow these steps to get the project running locally on your machine.

### Prerequisites
- Python 3.8 or higher installed on your system.
- An internet connection.

### Step 1: Clone or Download the Repository
Navigate to your desktop or desired folder:
```bash
cd Desktop/translation\ tool
```

### Step 2: Set up a Virtual Environment (Recommended)
Creating a virtual environment ensures dependencies do not conflict with other Python projects.
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
Install the required Python packages using `pip`:
```bash
pip install -r requirements.txt
```

### Step 4: Run the Flask Server
Start the backend API and server:
```bash
python app.py
```

### Step 5: View the Application
Open your web browser and go to:
```
http://127.0.0.1:5000/
```

## How It Works

1. **Frontend**: When you type text and click "Translate", `script.js` sends an asynchronous HTTP POST request (using `fetch`) to the Flask backend.
2. **Backend**: `app.py` receives the JSON payload, validates the input, and passes the text to the `deep-translator` package.
3. **API**: `deep-translator` fetches the translation and returns it.
4. **Result**: The Flask app sends the translated text back as a JSON response, which `script.js` then displays in the right-hand panel.

## Troubleshooting

- **ModuleNotFoundError**: Ensure you have activated your virtual environment and run `pip install -r requirements.txt`.
- **Speech Recognition/TTS Not Working**: These features rely on browser support. Ensure you are using a modern browser like Google Chrome or Edge.
- **Port 5000 is in use**: If Flask fails to start because port 5000 is occupied, you can change the port in `app.py` on the last line: `app.run(port=5001)`.

## Author
Built as an AI-assisted full-stack project!
