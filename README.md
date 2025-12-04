## Chemist POS with SQL-powered AI Agent

This project is a Django-based Chemist POS system with a LangChain + Gemini SQL agent.

### Running locally

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set environment variables for the AI agent:

```bash
set LANGSMITH_TRACING=true
set LANGSMITH_APIKEY=your_langsmith_key
set GEMINI_API_KEY=your_gemini_key
```

4. Apply migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

Visit the dashboard at `/`, POS at `/pos/`, auth at `/auth/login/`, and the AI agent API at `/api/agent/query/`.


