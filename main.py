
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from secrets import compare_digest
from html import escape

app = FastAPI()

# Session configuration
app.add_middleware(
    SessionMiddleware,
    secret_key="change-this-to-a-long-random-secret-key"
)

# Demo login credentials
VALID_USERNAME = "admin"
VALID_PASSWORD = "12345"


# HTML login page
def login_page(error=""):

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login Page</title>

        <style>
            body {{
                font-family: Arial;
                background: #f0f2f5;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }}

            .login-box {{
                background: white;
                padding: 30px;
                width: 300px;
                border-radius: 10px;
                box-shadow: 0 0 10px #ccc;
            }}

            input {{
                width: 100%;
                padding: 10px;
                margin: 10px 0;
                box-sizing: border-box;
            }}

            button {{
                width: 100%;
                padding: 10px;
                background: blue;
                color: white;
                border: none;
                cursor: pointer;
            }}

            .error {{
                color: red;
            }}
        </style>
    </head>

    <body>

        <div class="login-box">

            <h2>Login</h2>

            <p class="error">{escape(error)}</p>

            <form action="/login" method="post">

                <input
                    type="text"
                    name="username"
                    placeholder="Enter Username"
                    required
                >

                <input
                    type="password"
                    name="password"
                    placeholder="Enter Password"
                    required
                >

                <button type="submit">Login</button>

            </form>

        </div>

    </body>
    </html>
    """


# Route 1: Display login page
@app.get("/", response_class=HTMLResponse)
def home():

    return login_page()


# Route 2: Check username and password
@app.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    if (
        compare_digest(username, VALID_USERNAME)
        and compare_digest(password, VALID_PASSWORD)
    ):

        request.session["user"] = username

        return RedirectResponse(
            url="/success",
            status_code=303
        )

    return HTMLResponse(
        content=login_page("Invalid username or password"),
        status_code=401
    )


# Route 3: Display success page
@app.get("/success", response_class=HTMLResponse)
def success(request: Request):

    if "user" not in request.session:
        return RedirectResponse(url="/", status_code=303)

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login Successful</title>
    </head>

    <body style="text-align:center; font-family:Arial;">

        <h1 style="color:green;">
            Login Successful!
        </h1>

        <h3>Welcome to your dashboard.</h3>

        <a href="/logout">Logout</a>

    </body>
    </html>
    """


# Route 4: Logout
@app.get("/logout")
def logout(request: Request):

    request.session.clear()

    return RedirectResponse(url="/", status_code=303)
