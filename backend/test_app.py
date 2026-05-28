import pytest
import json
from app import app, db
from models import Todo


@pytest.fixture
def client():
    """
    Create a test client for the Flask app.
    Uses an in-memory SQLite database for testing.
    """
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.session.remove()
            db.drop_all()


@pytest.fixture
def sample_todo(client):
    """Create a sample todo for testing."""
    with app.app_context():
        todo = Todo(title="Test Todo", description="Test Description")
        db.session.add(todo)
        db.session.commit()
        todo_id = todo.id
    return todo_id


@pytest.fixture
def multiple_todos(client):
    """Create multiple todos for testing."""
    with app.app_context():
        todos = [
            Todo(title="Todo 1", description="Description 1", completed=False),
            Todo(title="Todo 2", description="Description 2", completed=True),
            Todo(title="Todo 3", description="Description 3", completed=False),
        ]
        for todo in todos:
            db.session.add(todo)
        db.session.commit()
        todo_ids = [todo.id for todo in todos]
    return todo_ids


class TestHealthCheck:
    """Test cases for health check endpoint."""
    
    def test_health_check(self, client):
        """Test health check endpoint returns 200."""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'ok'
        assert 'message' in data


class TestGetTodos:
    """Test cases for GET /api/todos endpoint."""
    
    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_all_todos(self, client, multiple_todos):
        """Test getting all todos."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 3
        
        # Verify todos are ordered by created_at desc (newest first)
        for todo in data:
            assert 'id' in todo
            assert 'title' in todo
            assert 'description' in todo
            assert 'completed' in todo
            assert 'created_at' in todo
    
    def test_get_todos_order(self, client, multiple_todos):
        """Test that todos are returned in descending order by creation date."""
        response = client.get('/api/todos')
        data = json.loads(response.data)
        
        # The last created todo should be first (Todo 3)
        assert data[0]['title'] == 'Todo 3'
        assert data[1]['title'] == 'Todo 2'
        assert data[2]['title'] == 'Todo 1'


class TestGetSingleTodo:
    """Test cases for GET /api/todos/<id> endpoint."""
    
    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a single existing todo."""
        response = client.get(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == sample_todo
        assert data['title'] == 'Test Todo'
        assert data['description'] == 'Test Description'
        assert data['completed'] is False
    
    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist."""
        response = client.get('/api/todos/9999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'


class TestCreateTodo:
    """Test cases for POST /api/todos endpoint."""
    
    def test_create_todo_with_title_only(self, client):
        """Test creating a todo with only title."""
        payload = {'title': 'New Todo'}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Todo'
        assert data['description'] is None
        assert data['completed'] is False
        assert 'id' in data
        assert 'created_at' in data
    
    def test_create_todo_with_title_and_description(self, client):
        """Test creating a todo with title and description."""
        payload = {
            'title': 'New Todo',
            'description': 'Detailed description'
        }
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Todo'
        assert data['description'] == 'Detailed description'
        assert data['completed'] is False
    
    def test_create_todo_with_whitespace_trimming(self, client):
        """Test that whitespace is trimmed from title and description."""
        payload = {
            'title': '  Trimmed Todo  ',
            'description': '  Trimmed Description  '
        }
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'Trimmed Todo'
        assert data['description'] == 'Trimmed Description'
    
    def test_create_todo_empty_description_becomes_none(self, client):
        """Test that empty description is stored as None."""
        payload = {
            'title': 'Todo',
            'description': '   '
        }
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['description'] is None
    
    def test_create_todo_missing_title(self, client):
        """Test creating a todo without title returns 400."""
        payload = {'description': 'No title'}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Title is required'
    
    def test_create_todo_empty_title(self, client):
        """Test creating a todo with empty title returns 400."""
        payload = {'title': '   '}
        response = client.post('/api/todos',
                              data=json.dumps(payload),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Title cannot be empty'
    
    def test_create_todo_no_json_data(self, client):
        """Test creating a todo without JSON data returns 400."""
        response = client.post('/api/todos',
                              data='not json',
                              content_type='application/json')
        assert response.status_code == 400
    
    def test_create_todo_empty_json(self, client):
        """Test creating a todo with empty JSON returns 400."""
        response = client.post('/api/todos',
                              data=json.dumps({}),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['error'] == 'Title is required'


class TestUpdateTodo:
    """Test cases for PUT /api/todos/<id> endpoint."""
    
    def test_update_todo_title(self, client, sample_todo):
        """Test updating only the title."""
        payload = {'title': 'Updated Title'}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Title'
        assert data['description'] == 'Test Description'
        assert data['completed'] is False
    
    def test_update_todo_description(self, client, sample_todo):
        """Test updating only the description."""
        payload = {'description': 'Updated Description'}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Test Todo'
        assert data['description'] == 'Updated Description'
    
    def test_update_todo_completed(self, client, sample_todo):
        """Test updating only the completed status."""
        payload = {'completed': True}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] is True
    
    def test_update_todo_all_fields(self, client, sample_todo):
        """Test updating all fields at once."""
        payload = {
            'title': 'Completely Updated',
            'description': 'New Description',
            'completed': True
        }
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Completely Updated'
        assert data['description'] == 'New Description'
        assert data['completed'] is True
    
    def test_update_todo_whitespace_trimming(self, client, sample_todo):
        """Test that whitespace is trimmed during update."""
        payload = {
            'title': '  Trimmed  ',
            'description': '  Also Trimmed  '
        }
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Trimmed'
        assert data['description'] == 'Also Trimmed'
    
    def test_update_todo_empty_description_becomes_none(self, client, sample_todo):
        """Test that empty description becomes None."""
        payload = {'description': '   '}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['description'] is None
    
    def test_update_todo_empty_title(self, client, sample_todo):
        """Test updating with empty title returns 400."""
        payload = {'title': '   '}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['error'] == 'Title cannot be empty'
    
    def test_update_todo_invalid_completed_type(self, client, sample_todo):
        """Test updating with non-boolean completed value returns 400."""
        payload = {'completed': 'not a boolean'}
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['error'] == 'Completed must be a boolean'
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist returns 404."""
        payload = {'title': 'Updated'}
        response = client.put('/api/todos/9999',
                             data=json.dumps(payload),
                             content_type='application/json')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['error'] == 'Todo not found'
    
    def test_update_todo_no_data(self, client, sample_todo):
        """Test updating without data returns 400."""
        response = client.put(f'/api/todos/{sample_todo}',
                             data=json.dumps({}),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['error'] == 'No data provided'
    
    def test_update_todo_no_json(self, client, sample_todo):
        """Test updating without JSON returns 400."""
        response = client.put(f'/api/todos/{sample_todo}',
                             data='not json',
                             content_type='application/json')
        assert response.status_code == 400


class TestDeleteTodo:
    """Test cases for DELETE /api/todos/<id> endpoint."""
    
    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting an existing todo."""
        response = client.delete(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        assert data['message'] == 'Todo deleted successfully'
        
        # Verify todo is actually deleted
        get_response = client.get(f'/api/todos/{sample_todo}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist returns 404."""
        response = client.delete('/api/todos/9999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'
    
    def test_delete_todo_from_multiple(self, client, multiple_todos):
        """Test deleting one todo from multiple todos."""
        todo_id = multiple_todos[1]
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        
        # Verify only one todo was deleted
        get_response = client.get('/api/todos')
        data = json.loads(get_response.data)
        assert len(data) == 2
        assert all(todo['id'] != todo_id for todo in data)


class TestErrorHandlers:
    """Test cases for error handlers."""
    
    def test_404_error_handler(self, client):
        """Test 404 error handler for non-existent endpoint."""
        response = client.get('/api/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Endpoint not found'
    
    def test_405_method_not_allowed(self, client):
        """Test method not allowed on health endpoint."""
        response = client.post('/api/health')
        assert response.status_code == 405


class TestTodoModel:
    """Test cases for Todo model."""
    
    def test_todo_to_dict(self, client, sample_todo):
        """Test Todo model to_dict method."""
        with app.app_context():
            todo = Todo.query.get(sample_todo)
            todo_dict = todo.to_dict()
            
            assert isinstance(todo_dict, dict)
            assert 'id' in todo_dict
            assert 'title' in todo_dict
            assert 'description' in todo_dict
            assert 'completed' in todo_dict
            assert 'created_at' in todo_dict
            assert todo_dict['created_at'].endswith('Z')
    
    def test_todo_repr(self, client, sample_todo):
        """Test Todo model __repr__ method."""
        with app.app_context():
            todo = Todo.query.get(sample_todo)
            repr_str = repr(todo)
            assert f'<Todo {sample_todo}:' in repr_str
            assert 'Test Todo' in repr_str


class TestIntegrationScenarios:
    """Integration test scenarios."""
    
    def test_full_crud_workflow(self, client):
        """Test complete CRUD workflow."""
        # Create
        create_payload = {
            'title': 'Integration Test Todo',
            'description': 'Testing full workflow'
        }
        create_response = client.post('/api/todos',
                                     data=json.dumps(create_payload),
                                     content_type='application/json')
        assert create_response.status_code == 201
        todo_id = json.loads(create_response.data)['id']
        
        # Read
        read_response = client.get(f'/api/todos/{todo_id}')
        assert read_response.status_code == 200
        
        # Update
        update_payload = {'completed': True}
        update_response = client.put(f'/api/todos/{todo_id}',
                                    data=json.dumps(update_payload),
                                    content_type='application/json')
        assert update_response.status_code == 200
        assert json.loads(update_response.data)['completed'] is True
        
        # Delete
        delete_response = client.delete(f'/api/todos/{todo_id}')
        assert delete_response.status_code == 200
        
        # Verify deletion
        verify_response = client.get(f'/api/todos/{todo_id}')
        assert verify_response.status_code == 404
    
    def test_multiple_operations(self, client):
        """Test multiple operations in sequence."""
        # Create multiple todos
        for i in range(5):
            payload = {'title': f'Todo {i}'}
            response = client.post('/api/todos',
                                  data=json.dumps(payload),
                                  content_type='application/json')
            assert response.status_code == 201
        
        # Get all todos
        response = client.get('/api/todos')
        todos = json.loads(response.data)
        assert len(todos) == 5
        
        # Update some todos
        for todo in todos[:3]:
            payload = {'completed': True}
            response = client.put(f'/api/todos/{todo["id"]}',
                                 data=json.dumps(payload),
                                 content_type='application/json')
            assert response.status_code == 200
        
        # Delete some todos
        for todo in todos[3:]:
            response = client.delete(f'/api/todos/{todo["id"]}')
            assert response.status_code == 200
        
        # Verify final state
        response = client.get('/api/todos')
        remaining_todos = json.loads(response.data)
        assert len(remaining_todos) == 3
        assert all(todo['completed'] for todo in remaining_todos)

# Made with Bob
