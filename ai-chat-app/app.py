from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey123'
socketio = SocketIO(app, cors_allowed_origins='*', async_mode='threading')

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

conversation_history = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('status', {'msg': 'Connected to server!'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('user_message')
def handle_message(data):
    user_message = data.get('message', '').strip()
    username = data.get('username', 'User').strip()
    if not user_message:
        return
    conversation_history.append({'role': 'user', 'content': f'{username}: {user_message}'})
    emit('user_message', {'username': username, 'message': user_message}, broadcast=True)
    try:
        response = client.chat.completions.create(
            model='llama-3.1-8b-instant',
            messages=[
                {'role': 'system', 'content': 'You are a helpful and friendly AI assistant in a real-time chat app. Keep responses concise and conversational.'},
                *conversation_history
            ],
            max_tokens=500,
            temperature=0.7
        )
        ai_reply = response.choices[0].message.content
        conversation_history.append({'role': 'assistant', 'content': ai_reply})
        if len(conversation_history) > 20:
            conversation_history.pop(0)
        emit('ai_message', {'message': ai_reply}, broadcast=True)
    except Exception as e:
        emit('ai_message', {'message': f'Sorry, I ran into an error: {str(e)}'}, broadcast=True)

if __name__ == '__main__':
    print('Server running on http://localhost:5000')
    socketio.run(app, debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
