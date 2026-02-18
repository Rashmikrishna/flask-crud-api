from flask import Flask
from flask_restx import Api, Resource, fields

app = Flask(__name__)
api = Api(app, version='1.0', title='Todo API',
          description='A simple CRUD API')

ns = api.namespace('todos', description='Todo operations')

# In-memory database (for learning only)
TODOS = {}

todo_model = api.model('Todo', {
    'id': fields.String(required=True, description='The todo ID'),
    'task': fields.String(required=True, description='The task description')
})

@ns.route('/')
class TodoList(Resource):

    @ns.marshal_list_with(todo_model)
    def get(self):
        """List all todos"""
        return list(TODOS.values())

    @ns.expect(todo_model)
    @ns.marshal_with(todo_model)
    def post(self):
        """Create a new todo"""
        data = api.payload
        TODOS[data['id']] = data
        return data, 201


@ns.route('/<string:id>')
class Todo(Resource):

    @ns.marshal_with(todo_model)
    def get(self, id):
        """Get a todo by ID"""
        return TODOS.get(id)

    def delete(self, id):
        """Delete a todo"""
        if id in TODOS:
            del TODOS[id]
            return {"message": "Deleted"}, 200
        return {"message": "Not found"}, 404


if __name__ == '__main__':
    app.run(debug=True)