# AI Task Manager API (Django + Gemini AI)

A Django REST Framework (DRF) API that integrates Google Gemini AI to convert unstructured text into actionable task lists.

## Features
- *AI Task Generator:* Parses user input paragraphs into clear, structured task lists via /api/api/ai-tasks/.
- *Task Management:* Standard CRUD operations for managing tasks.
- *Secure Configuration:* API credentials managed securely using environment variables (.env).

## Tech Stack
- Python, Django, Django REST Framework
- Google Gemini API (google-genai)
- python-dotenv

## Setup
1. Install dependencies: pip install django djangorestframework google-genai python-dotenv
2. Create a .env file and add GEMINI_API_KEY=your_api_key_here
3. Run the server: python manage.py runserver