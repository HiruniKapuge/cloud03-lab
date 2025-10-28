from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'message': 'Welcome to Cloud03 Lab!',
        'status': 'running',
        'version': '1.0.0'
    })

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy'
    })

@app.route('/info')
def info():
    return jsonify({
        'app': 'cloud03-lab',
        'environment': os.getenv('ENVIRONMENT', 'development'),
        'host': os.getenv('HOSTNAME', 'unknown')
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('ENVIRONMENT', 'development') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
