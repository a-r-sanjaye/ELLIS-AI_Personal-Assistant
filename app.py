from flask import Flask, request, jsonify, send_from_directory
import os
from brain import ask_ai
from memory import init_memory, get_recent_conversations

app = Flask(__name__, 
            static_folder='ellis-frontend', 
            static_url_path='')

# Initialize memory on startup
init_memory()

@app.route('/')
def index():
    return send_from_directory('ellis-frontend', 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('text', '')
    
    if not user_message:
        return jsonify({'ellis': "I didn't catch that. Could you repeat?"}), 400
    
    try:
        response = ask_ai(user_message)
        return jsonify({'ellis': response})
    except Exception as e:
        print(f"Error in chat: {e}")
        return jsonify({'ellis': "Sorry, my brain is a bit scrambled right now. Try again?"}), 500

@app.route('/history', methods=['GET'])
def history():
    limit = request.args.get('limit', default=10, type=int)
    convs = get_recent_conversations(limit=limit)
    # Format for frontend: list of {user, ai}
    return jsonify([{'user': c[0], 'ai': c[1]} for c in convs])

if __name__ == '__main__':
    print("===================================")
    print("    ELLIS Web Server Started")
    print("    Access at http://127.0.0.1:5000")
    print("===================================")
    app.run(debug=True, port=5000)
