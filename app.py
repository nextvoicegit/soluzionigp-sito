from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/cookie')
def cookie():
    return render_template('cookie.html')

@app.route('/contatti', methods=['POST'])
def contatti():
    data = request.json
    return jsonify({'status': 'ok', 'message': 'Messaggio ricevuto'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
