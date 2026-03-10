# Science and Math AI Teaching Assistant - Quiz 4

A full-stack web application featuring an AI-powered "Teacher" persona that helps 5th-grade students with science and math questions. The system is built using a Django backend and a React frontend, integrated with the Gemini AI API.

## Project Structure
- **/backend**: Django server handling API requests and AI logic.
- **/frontend**: React application providing the chat interface.

## Features
- **Teacher Persona**: AI is strictly instructed to act as a 5th-grade teacher.
- **Topic Filtering**: Filters out non-academic or advanced topics unsuitable for children.
- **Smart Error Handling**: Includes Exponential Backoff and 429 Rate Limit handling to manage API quotas gracefully.
- **Auto-Scroll UI**: Chat window automatically scrolls to the latest message.

# Setup Instructions

### 1. Backend Setup (Django)
1. Open a terminal in the `/backend` folder.
2. Create and activate a virtual environment:
   - Windows: `python -m venv .venv` then `.venv\Scripts\activate`
3. Install the required libraries:
   ```bash
   pip install django django-cors-headers google-genai python-dotenv
4. Create a .env file in the /backend folder and add your key:
   GEMINI_API_KEY=YOUR_ACTUAL_API_KEY_HERE
   DEBUG=True
   SECRET_KEY=your_secret_key_here
5. Run migrations and start the server:
   python manage.py migrate
   python manage.py runserver

### 2. Frontend Setup (React)
1. Open a terminal in the /frontend folder.
2. Install dependencies:
   npm install
3. Start the application:
   npm start
