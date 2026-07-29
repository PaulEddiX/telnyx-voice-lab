from dotenv import load_dotenv
from flask import Flask, jsonify, request
import os

load_dotenv()
app = Flask(__name__)

@app.get('/health')
def health():
    return jsonify({'status': 'ok', 'service': 'telnyx-voice-lab'})

@app.post('/webhooks/voice')
def voice_webhook():
    payload = request.get_json(silent=True) or {}
    event_type = payload.get('data', {}).get('event_type', 'unknown')
    app.logger.info('Voice event: %s', event_type)
    return jsonify({'received': True, 'event_type': event_type})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '8080')))
