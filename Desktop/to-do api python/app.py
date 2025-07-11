from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
DATA_FILE = 'todos.json'

# Load existing todos
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'r') as file:
        todos = json.load(file)
        current_id = max([todo['id'] for todo in todos], default=0) + 1
else:
    todos = []
    current_id = 1

def save_todos():
    with open(DATA_FILE, 'w') as file:
        json.dump(todos, file, indent=2)

@app.route('/')
def home():
    return "🚀 Todo List API is running!"

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def create_todo():
    global current_id
    data = request.get_json()
    if not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    todo = {
        'id': current_id,
        'title': data['title'],
        'completed': False
    }
    todos.append(todo)
    current_id += 1
    save_todos()
    return jsonify(todo), 201

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['title'] = data.get('title', todo['title'])
            todo['completed'] = data.get('completed', todo['completed'])
            save_todos()
            return jsonify(todo)
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todos.remove(todo)
            save_todos()
            return jsonify({'message': 'Todo deleted'})
    return jsonify({'error': 'Todo not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    