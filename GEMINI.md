# GEMINI.md

## Project Overview
This is a standard FastAPI project providing a basic web API. It uses `uvicorn` as the ASGI server and includes a few example endpoints.

- **Main Technologies:** Python 3.x, FastAPI, Uvicorn.
- **Architecture:** The core logic is currently contained within `main.py`, following a typical small-scale FastAPI application structure.

## Building and Running

### Environment Setup
1. Ensure Python 3.x is installed.
2. Create and activate a virtual environment (already present as `v_env`).
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

### Running the Application
To start the development server with auto-reload:
```powershell
uvicorn main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

### Testing
- **Manual Testing:** Use the `test_main.http` file (compatible with JetBrains IDEs or VS Code REST Client) to send requests to the running server.
- **Interactive Docs:** Visit `http://127.0.0.1:8000/docs` for the Swagger UI or `http://127.0.0.1:8000/redoc` for ReDoc.

## Development Conventions
- **Asynchronous Code:** Prefer `async def` for path operation functions unless they perform blocking I/O without an async equivalent.
- **Type Hinting:** Use Python type hints for request parameters and return values to leverage FastAPI's automatic validation and documentation.
- **Dependencies:** List all production dependencies in `requirements.txt`.
