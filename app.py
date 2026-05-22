from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from deep_translator import GoogleTranslator
import logging

app = Flask(__name__, template_folder='Frontend', static_folder='Frontend', static_url_path='/static')
CORS(app) # Enable CORS for all routes

# Configure basic logging
logging.basicConfig(level=logging.INFO)

@app.route('/')
def index():
    """
    Serve the main frontend application.
    Flask will automatically look for 'index.html' in the 'templates' folder.
    """
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    """
    API Endpoint to translate text.
    Expects JSON: { "text": "...", "source_lang": "...", "target_lang": "..." }
    """
    try:
        # Parse the JSON request data
        data = request.get_json() or {}
        
        # Extract fields
        text = data.get('text', '').strip()
        source_lang = data.get('source_lang', 'auto')
        target_lang = data.get('target_lang', 'en')

        # Input validation
        if not text:
            return jsonify({'error': 'No text provided for translation.'}), 400
        
        if not target_lang:
            return jsonify({'error': 'Target language is required.'}), 400

        # Perform translation using deep_translator (Google Translate fallback)
        # It handles 'auto' for source_lang out of the box
        translated_text = GoogleTranslator(source=source_lang, target=target_lang).translate(text)

        # Return successful response
        return jsonify({
            'success': True,
            'translated_text': translated_text,
            'source_lang': source_lang,
            'target_lang': target_lang
        })

    except Exception as e:
        # Log the error for debugging purposes
        logging.error(f"Translation Error: {str(e)}")
        # Return a graceful error message to the client
        return jsonify({
            'success': False,
            'error': 'Failed to translate text. Please try again later.'
        }), 500

if __name__ == '__main__':
    # Run the Flask development server on port 5000
    app.run(debug=True, host='0.0.0.0', port=5000)