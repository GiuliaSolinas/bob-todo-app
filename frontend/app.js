/*
 * ============================================================================
 * TODO APP - FRONTEND JAVASCRIPT
 * ============================================================================
 * This file handles all the client-side logic for our Todo application.
 * It communicates with a backend API to perform CRUD operations (Create, Read,
 * Update, Delete) on todo items.
 * 
 * KEY CONCEPTS COVERED:
 * - Asynchronous JavaScript (async/await)
 * - API calls using the Fetch API
 * - Error handling with try-catch blocks
 * - DOM manipulation
 * - Event handling and delegation
 */

// ============================================================================
// CONFIGURATION
// ============================================================================

/*
 * API_BASE_URL: The base URL for our backend API
 * 
 * This constant defines where our backend server is running. All API requests
 * will be made to endpoints that start with this URL. For example:
 * - GET http://localhost:5000/api/todos (fetch all todos)
 * - POST http://localhost:5000/api/todos (create a new todo)
 * 
 * In production, this would be changed to your actual server URL.
 */
const API_BASE_URL = 'http://localhost:5000/api';

// ============================================================================
// DOM ELEMENT REFERENCES
// ============================================================================

/*
 * We store references to frequently-used DOM elements in variables.
 * This is more efficient than calling document.getElementById() every time
 * we need to access these elements.
 * 
 * - todoInput: The text input field where users type new todos
 * - addBtn: The button that triggers adding a new todo
 * - todoList: The container div where all todo items are displayed
 */
const todoInput = document.getElementById('todo-input');
const addBtn = document.getElementById('add-btn');
const todoList = document.getElementById('todo-list');

// ============================================================================
// API FUNCTIONS - READING DATA
// ============================================================================

/*
 * fetchTodos() - Retrieves all todos from the backend API
 * 
 * PURPOSE:
 * This function fetches the complete list of todos from our backend server
 * and displays them on the page.
 * 
 * WHY ASYNC/AWAIT?
 * - API calls take time (network latency, server processing)
 * - We use 'async' to mark this function as asynchronous
 * - We use 'await' to pause execution until the API responds
 * - This prevents the browser from freezing while waiting for data
 * - Without async/await, we'd need complex callback chains or promises
 * 
 * HOW THE API CALL WORKS:
 * 1. fetch() sends an HTTP GET request to the server
 * 2. The server processes the request and sends back a response
 * 3. We check if the response is successful (response.ok)
 * 4. We parse the JSON data from the response body
 * 5. We pass the data to renderTodos() to display it
 * 
 * ERROR HANDLING:
 * - try-catch block catches any errors that occur during the process
 * - Errors could be: network failure, server down, invalid response, etc.
 * - We log the error to the console for debugging
 * - We show a user-friendly alert message
 * - The app continues to work even if this request fails
 */
async function fetchTodos() {
    try {
        // Send GET request to fetch all todos
        // 'await' pauses here until the server responds
        const response = await fetch(`${API_BASE_URL}/todos`);
        
        // Check if the HTTP response indicates success (status 200-299)
        // If not, throw an error to jump to the catch block
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        // Parse the JSON response body into a JavaScript array
        // 'await' is needed because .json() is also asynchronous
        const todos = await response.json();
        
        // Display the todos on the page
        renderTodos(todos);
    } catch (error) {
        // This block executes if ANY error occurs in the try block
        // Log detailed error info for developers
        console.error('Error fetching todos:', error);
        
        // Show user-friendly error message
        alert('Failed to load todos. Please check if the server is running.');
    }
}

// ============================================================================
// DOM MANIPULATION FUNCTIONS
// ============================================================================

/*
 * renderTodos() - Displays todos in the user interface
 * 
 * PURPOSE:
 * Takes an array of todo objects and creates HTML elements to display them.
 * This function is called whenever we need to refresh the todo list display.
 * 
 * HOW IT WORKS:
 * 1. Clear all existing todo items from the display
 * 2. Loop through each todo in the array
 * 3. Create a new div element for each todo
 * 4. Add appropriate CSS classes (including 'completed' if needed)
 * 5. Set the HTML content with the todo title and action buttons
 * 6. Append the new element to the todo list container
 * 
 * SECURITY NOTE:
 * We use escapeHtml() to prevent XSS (Cross-Site Scripting) attacks.
 * This ensures user input is displayed as text, not executed as code.
 * 
 * @param {Array} todos - Array of todo objects from the API
 */
function renderTodos(todos) {
    // Clear existing todos to avoid duplicates
    // Setting innerHTML to empty string removes all child elements
    todoList.innerHTML = '';
    
    // Loop through each todo and create a visual representation
    // forEach is a modern JavaScript way to iterate over arrays
    todos.forEach(todo => {
        // Create a new div element for this todo item
        const todoItem = document.createElement('div');
        
        // Set CSS class: 'todo-item' always, 'completed' if todo is done
        // The ternary operator (? :) is a shorthand if-else
        todoItem.className = `todo-item${todo.completed ? ' completed' : ''}`;
        
        // Store the todo's ID in a data attribute for later reference
        // This allows us to identify which todo was clicked
        todoItem.dataset.id = todo.id;
        
        // Set the inner HTML structure of the todo item
        // Template literals (backticks) allow multi-line strings and ${} interpolation
        todoItem.innerHTML = `
            <span class="todo-title">${escapeHtml(todo.title)}</span>
            <div class="todo-actions">
                <button class="complete-btn" data-id="${todo.id}">
                    ${todo.completed ? 'Undo' : 'Complete'}
                </button>
                <button class="delete-btn" data-id="${todo.id}">Delete</button>
            </div>
        `;
        
        // Add the newly created todo item to the list container
        todoList.appendChild(todoItem);
    });
}

/*
 * escapeHtml() - Prevents XSS attacks by escaping HTML characters
 * 
 * PURPOSE:
 * Converts potentially dangerous HTML characters into safe text.
 * This prevents malicious users from injecting scripts into our app.
 * 
 * HOW IT WORKS:
 * 1. Create a temporary div element (not added to the page)
 * 2. Set its textContent (which automatically escapes HTML)
 * 3. Read back the innerHTML (which gives us the escaped version)
 * 
 * EXAMPLE:
 * Input:  "<script>alert('hack')</script>"
 * Output: "<script>alert('hack')</script>"
 * 
 * The browser will display the text literally instead of executing it.
 * 
 * @param {string} text - The text to escape
 * @returns {string} - HTML-safe version of the text
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ============================================================================
// API FUNCTIONS - CREATING DATA
// ============================================================================

/*
 * addTodo() - Creates a new todo item via the API
 * 
 * PURPOSE:
 * Sends the user's input to the backend to create a new todo item.
 * 
 * WHY ASYNC/AWAIT?
 * - We need to wait for the server to create the todo
 * - After creation, we need to wait for the updated list
 * - async/await makes this sequential process readable
 * 
 * HOW THE API CALL WORKS:
 * 1. Validate that the user entered something
 * 2. Send a POST request with the todo data in JSON format
 * 3. The server creates the todo and returns a response
 * 4. We check if the creation was successful
 * 5. We clear the input field and refresh the todo list
 * 
 * HTTP METHOD: POST
 * - POST is used for creating new resources
 * - We send data in the request body as JSON
 * - We must set the Content-Type header to 'application/json'
 * 
 * ERROR HANDLING:
 * - Validates input before making the API call
 * - Catches network errors, server errors, or invalid responses
 * - Shows user-friendly error messages
 * - Doesn't clear the input if there's an error (user can retry)
 */
async function addTodo() {
    // Get the text from the input field and remove whitespace
    // .trim() removes spaces from the beginning and end
    const title = todoInput.value.trim();
    
    // Validate that the user actually entered something
    // Empty strings are "falsy" in JavaScript
    if (!title) {
        alert('Please enter a todo title');
        return; // Exit the function early
    }
    
    try {
        // Send POST request to create a new todo
        // We need to specify the HTTP method, headers, and body
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST', // POST method for creating resources
            headers: {
                // Tell the server we're sending JSON data
                'Content-Type': 'application/json',
            },
            // Convert JavaScript object to JSON string
            // The server expects: { "title": "todo text" }
            body: JSON.stringify({ title }),
        });
        
        // Check if the server successfully created the todo
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        // Clear the input field so user can add another todo
        todoInput.value = '';
        
        // Refresh the todo list to show the new item
        // 'await' ensures we wait for the fetch to complete
        await fetchTodos();
    } catch (error) {
        // Handle any errors that occurred during the process
        console.error('Error adding todo:', error);
        alert('Failed to add todo. Please try again.');
    }
}

// ============================================================================
// API FUNCTIONS - UPDATING DATA
// ============================================================================

/*
 * toggleComplete() - Toggles a todo's completion status
 * 
 * PURPOSE:
 * Updates a todo's completed status (true/false) on the server.
 * 
 * WHY ASYNC/AWAIT?
 * - We need to wait for the server to update the database
 * - After updating, we need to wait for the refreshed list
 * - This ensures the UI stays in sync with the server
 * 
 * HOW THE API CALL WORKS:
 * 1. Send a PUT request to the specific todo's endpoint
 * 2. Include the new completion status in the request body
 * 3. The server updates the database
 * 4. We refresh the list to show the updated status
 * 
 * HTTP METHOD: PUT
 * - PUT is used for updating existing resources
 * - We send the updated data in JSON format
 * - The URL includes the todo's ID to specify which one to update
 * 
 * @param {string|number} id - The ID of the todo to update
 * @param {boolean} currentStatus - The current completion status
 */
async function toggleComplete(id, currentStatus) {
    try {
        // Send PUT request to update the todo
        // Note: URL includes the specific todo's ID
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'PUT', // PUT method for updating resources
            headers: {
                'Content-Type': 'application/json',
            },
            // Toggle the status: if true, make false; if false, make true
            // The ! operator inverts a boolean value
            body: JSON.stringify({ completed: !currentStatus }),
        });
        
        // Check if the update was successful
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        // Refresh the todo list to show the updated status
        await fetchTodos();
    } catch (error) {
        console.error('Error toggling todo completion:', error);
        alert('Failed to update todo. Please try again.');
    }
}

// ============================================================================
// API FUNCTIONS - DELETING DATA
// ============================================================================

/*
 * deleteTodo() - Removes a todo from the database
 * 
 * PURPOSE:
 * Permanently deletes a todo item from the server.
 * 
 * WHY ASYNC/AWAIT?
 * - We need to wait for the server to delete the todo
 * - After deletion, we need to wait for the updated list
 * - This ensures the deleted item is removed from the UI
 * 
 * HOW THE API CALL WORKS:
 * 1. Send a DELETE request to the specific todo's endpoint
 * 2. The server removes the todo from the database
 * 3. We refresh the list to remove it from the display
 * 
 * HTTP METHOD: DELETE
 * - DELETE is used for removing resources
 * - No request body is needed (the URL specifies what to delete)
 * - The server returns a success/failure status
 * 
 * @param {string|number} id - The ID of the todo to delete
 */
async function deleteTodo(id) {
    try {
        // Send DELETE request to remove the todo
        // The URL includes the todo's ID to specify which one to delete
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'DELETE', // DELETE method for removing resources
        });
        
        // Check if the deletion was successful
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        // Refresh the todo list to remove the deleted item from display
        await fetchTodos();
    } catch (error) {
        console.error('Error deleting todo:', error);
        alert('Failed to delete todo. Please try again.');
    }
}

// ============================================================================
// EVENT LISTENERS
// ============================================================================

/*
 * Event listeners respond to user interactions (clicks, key presses, etc.)
 * They connect user actions to our functions.
 */

// Listen for clicks on the "Add" button
// When clicked, call the addTodo function
addBtn.addEventListener('click', addTodo);

/*
 * Listen for key presses in the input field
 * If the user presses Enter, add the todo (same as clicking the button)
 * This improves user experience - users can add todos without using the mouse
 */
todoInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        addTodo();
    }
});

/*
 * EVENT DELEGATION for Complete and Delete buttons
 * 
 * WHY EVENT DELEGATION?
 * - Todo items are created dynamically (they don't exist when the page loads)
 * - Instead of adding listeners to each button, we listen on the parent container
 * - When a click happens, we check which button was clicked
 * - This is more efficient and works for dynamically created elements
 * 
 * HOW IT WORKS:
 * 1. User clicks somewhere in the todo list
 * 2. The event "bubbles up" from the clicked element to the parent
 * 3. We check if the clicked element is a button we care about
 * 4. We extract the todo ID from the button's data attribute
 * 5. We call the appropriate function (toggle or delete)
 */
todoList.addEventListener('click', async (e) => {
    // e.target is the element that was actually clicked
    const target = e.target;
    
    // Check if the clicked element is a "Complete" button
    if (target.classList.contains('complete-btn')) {
        // Get the todo ID from the button's data attribute
        const id = target.dataset.id;
        
        // Find the parent todo item to check its current status
        // .closest() searches up the DOM tree for a matching element
        const todoItem = target.closest('.todo-item');
        const isCompleted = todoItem.classList.contains('completed');
        
        // Toggle the completion status
        // 'await' ensures we wait for the operation to complete
        await toggleComplete(id, isCompleted);
    }
    
    // Check if the clicked element is a "Delete" button
    if (target.classList.contains('delete-btn')) {
        // Get the todo ID from the button's data attribute
        const id = target.dataset.id;
        
        // Ask for confirmation before deleting
        // confirm() shows a browser dialog with OK/Cancel buttons
        if (confirm('Are you sure you want to delete this todo?')) {
            // Only delete if the user clicked OK
            await deleteTodo(id);
        }
    }
});

// ============================================================================
// INITIALIZATION
// ============================================================================

/*
 * DOMContentLoaded event fires when the HTML is fully loaded and parsed
 * 
 * WHY WAIT FOR DOMContentLoaded?
 * - We need to ensure all HTML elements exist before we try to use them
 * - If we try to access elements before they're loaded, we'll get errors
 * - This event guarantees the page is ready for JavaScript interaction
 * 
 * WHAT HAPPENS HERE:
 * - We fetch all todos from the server
 * - This populates the page with existing todos when the user first loads it
 */
document.addEventListener('DOMContentLoaded', () => {
    fetchTodos();
});

// Made with Bob
