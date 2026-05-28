# Todo App Frontend - Usage Guide

A simple, responsive todo application frontend that connects to a Flask backend API.

## Prerequisites

Before using the frontend, ensure the following:

1. **Backend Server Running**: The Flask backend must be running on `http://localhost:5000`
   - Navigate to the `backend` directory
   - Run: `python3 app.py`
   - Verify the server is running by checking the terminal output

2. **Modern Web Browser**: Use a recent version of Chrome, Firefox, Safari, or Edge

## How to Use

### Opening the Application

1. **Option 1: Direct File Open**
   - Navigate to the `frontend` directory
   - Double-click `index.html` to open it in your default browser
   - Or right-click `index.html` → "Open with" → Choose your browser

2. **Option 2: Using a Local Server (Recommended)**
   ```bash
   cd frontend
   python3 -m http.server 8080
   ```
   Then open `http://localhost:8080` in your browser

### Using the Todo App

1. **Add a Todo**
   - Type your todo title in the input field
   - Click the "Add Todo" button or press Enter
   - The new todo will appear at the top of the list

2. **Complete a Todo**
   - Click the "Complete" button next to a todo
   - The todo will be marked with a strikethrough
   - Click "Undo" to mark it as incomplete again

3. **Delete a Todo**
   - Click the "Delete" button next to a todo
   - Confirm the deletion in the popup dialog
   - The todo will be permanently removed

## Features

- ✅ Create new todos
- ✅ Mark todos as complete/incomplete
- ✅ Delete todos
- ✅ Responsive design (works on mobile and desktop)
- ✅ Real-time updates with backend API
- ✅ Input validation and error handling

## API Endpoints Used

The frontend communicates with the following backend endpoints:

- `GET /api/todos` - Fetch all todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/<id>` - Update a todo (toggle completion)
- `DELETE /api/todos/<id>` - Delete a todo

## Troubleshooting

### "Failed to load todos" Error

**Problem**: The frontend cannot connect to the backend API.

**Solutions**:
1. Verify the backend server is running on port 5000
2. Check the terminal where you started the backend for any errors
3. Ensure no firewall is blocking localhost connections
4. Try accessing `http://localhost:5000/api/health` in your browser - you should see `{"status":"ok"}`

### CORS Errors in Browser Console

**Problem**: Browser blocks requests due to CORS policy.

**Solutions**:
1. Ensure Flask-CORS is installed: `pip install Flask-CORS`
2. Verify the backend has CORS enabled (it should be by default)
3. Restart the backend server after any configuration changes

### Todos Not Appearing

**Problem**: The list is empty even after adding todos.

**Solutions**:
1. Check the browser console (F12) for JavaScript errors
2. Verify the backend database exists: `backend/todos.db`
3. Try refreshing the page (F5)
4. Clear browser cache and reload

### Port 5000 Already in Use

**Problem**: Backend won't start because port 5000 is occupied.

**Solutions**:
1. Find and kill the process using port 5000:
   ```bash
   lsof -ti:5000 | xargs kill -9
   ```
2. Or change the backend port in `backend/app.py` and update `frontend/app.js` accordingly

## Technical Details

- **Frontend Framework**: Vanilla JavaScript (no frameworks)
- **Styling**: Custom CSS with responsive design
- **API Communication**: Fetch API for HTTP requests
- **Backend URL**: `http://localhost:5000/api`

## File Structure

```
frontend/
├── index.html      # Main HTML structure
├── styles.css      # Styling and responsive design
├── app.js          # JavaScript logic and API integration
└── USAGE.md        # This file
```

## Browser Compatibility

- Chrome/Edge: ✅ Fully supported
- Firefox: ✅ Fully supported
- Safari: ✅ Fully supported
- Internet Explorer: ❌ Not supported (use a modern browser)

## Development Notes

- The app uses ES6+ JavaScript features
- All API calls include proper error handling
- Input is sanitized to prevent XSS attacks
- The UI updates automatically after each operation

## Support

If you encounter issues:
1. Check the browser console for errors (F12 → Console tab)
2. Verify the backend is running and accessible
3. Ensure all prerequisites are met
4. Review the troubleshooting section above

---

Made with Bob 🤖