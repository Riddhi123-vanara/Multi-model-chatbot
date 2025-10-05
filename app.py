from flask import Flask, render_template, request, jsonify
from chatbot import MultiModelChatBot
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'a1b2c3d4e5f6...'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

chatbot = MultiModelChatBot()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_input = request.form.get('message', '')
        image_file = request.form.get('image')

        if not user_input and not image_file:
            return jsonify({'error': 'No input provided'}), 400
        
        response = chatbot.process_message(user_input, image_file)

        return jsonify(response)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    @app.route('/history', methods=['GET'])
    def get_history():
        chatbot.clear_history()
        return jsonify({'status': 'success'})
    
    if __name__ == __main__:
        app.run(debug=True, host='0.0.0.0', port=5000)
        