# Uvicorn start and stop scripts (Windows)

These scripts are designed for your FastAPI project where `main.py` contains
the FastAPI application object named `app`.

## Files

- `start_server.bat` — starts Uvicorn on port 9000.
- `stop_server.bat` — stops the process listening on port 9000.

## Setup

1. Extract/copy both `.bat` files into the same folder as `main.py`.
2. Make sure FastAPI and Uvicorn are installed.
3. If your project uses a virtual environment named `.venv`, keep that
   `.venv` folder in the same project folder. The start script will use
   `.venv\Scripts\python.exe` automatically when it exists.
4. Otherwise, the start script uses the `python` command available on PATH.

Your folder should look like this:

    webserver/
      main.py
      start_server.bat
      stop_server.bat
      .venv/                 (optional)

## Start the server

Double-click `start_server.bat`.

It opens a separate Command Prompt window and runs:

    python -m uvicorn main:app --reload --port 9000

Open this address in your browser:

    http://127.0.0.1:9000

FastAPI documentation:

    http://127.0.0.1:9000/docs

Keep the Uvicorn Command Prompt window open while the server is running.

## Stop the server

Double-click `stop_server.bat`.

It finds the process listening on port 9000 and terminates it. This is a
force-stop, so use it only for the server you intend to stop.

IMPORTANT: If another application is using port 9000, this script may stop
that application too. Do not use port 9000 for another service while using
this stop script.

## Change the port

If you change the port in `start_server.bat`, also change the `PORT` value
in `stop_server.bat` to the same number.

For example, to use port 8000:
- In `start_server.bat`, replace `--port 9000` with `--port 8000`.
- In `stop_server.bat`, replace `set "PORT=9000"` with `set "PORT=8000"`.

Then open `http://127.0.0.1:8000`.

## Notes

- `main.py` is not modified by these scripts.
- `--reload` is intended for development, not production deployment.
- If the start script says Uvicorn cannot be found, install the packages in
  the same Python environment used by the script:

      python -m pip install fastapi "uvicorn[standard]"
