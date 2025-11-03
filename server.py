from flask import Flask, render_template, request, send_from_directory
from flask_socketio import SocketIO, join_room, emit

app = Flask(__name__, static_folder='static', template_folder='templates')
app.config['SECRET_KEY'] = 'dev'
socketio = SocketIO(app, cors_allowed_origins='*')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/p2p')
def p2p():
    return render_template('p2p.html')

@socketio.on('join')
def on_join(data):
    room = data.get('room')
    if not room: return
    join_room(room)
    emit('joined', {'room': room}, to=request.sid)

@socketio.on('message')
def on_message(data):
    room = data.get('room')
    txt  = data.get('text', '')
    if not room: return
    emit('message', {'from': request.sid, 'text': txt}, room=room)

@socketio.on('signal')
def on_signal(data):
    room = data.get('room')
    if not room: return
    emit('signal', data, room=room, include_self=False)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
