from flask import Flask, redirect, url_for, session, jsonify, render_template_string
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
app.secret_key = "SIA_LAB_SECRET_KEY" 

oauth = OAuth(app)

# ii. Configure GitHub OAuth
github = oauth.register(
    name='github',
    client_id='Ov23liVxaaH689WtPfwq',
    client_secret='134da4c09eab8decd984e323077a4a773ab31a0e',
    access_token_url='https://github.com/login/oauth/access_token',
    authorize_url='https://github.com/login/oauth/authorize',
    api_base_url='https://api.github.com/',
    client_kwargs={'scope': 'user:email'},
)

# iii. NEW: Visual Login Page
@app.route('/')
@app.route('/login')
def login():
    # If already logged in, go to profile
    if 'user' in session:
        return redirect(url_for('profile'))
    
    # Simple HTML for the Login Page (Requirement V.1)
    login_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SIA Lab - Login</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .login-container { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); text-align: center; width: 350px; }
            h2 { color: #333; margin-bottom: 10px; }
            p { color: #666; margin-bottom: 30px; font-size: 14px; }
            .btn-github { background-color: #24292e; color: white; padding: 12px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; display: flex; align-items: center; justify-content: center; transition: 0.3s; }
            .btn-github:hover { background-color: #444; transform: translateY(-2px); }
        </style>
    </head>
    <body>
        <div class="login-container">
            <h2>SIA Lab Login</h2>
            <p>Securing APIs using OAuth 2.0</p>
            <a href="/authorize" class="btn-github">Sign in with GitHub</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(login_html)

# Route to trigger the actual GitHub Redirect
@app.route('/authorize')
def authorize():
    redirect_uri = url_for('callback', _external=True)
    return github.authorize_redirect(redirect_uri)

# iv. Create Callback Route
@app.route('/callback')
def callback():
    token = github.authorize_access_token()
    resp = github.get('user')
    user = resp.json()
    session['user'] = user
    return redirect(url_for('profile'))

# v. Create Protected API
@app.route('/profile')
def profile():
    if 'user' not in session:
        # Requirement V.4: Unauthorized Access
        return "<h1>401 Unauthorized</h1><p>You must login first.</p><a href='/login'>Go to Login</a>", 401
    
    # Requirement V.3: Successful Login
    user_data = session['user']
    return f"""
    <h1>Welcome, {user_data.get('name', 'User')}!</h1>
    <p>You have successfully authenticated via GitHub.</p>
    <pre>{jsonify(user_data).get_data(as_text=True)}</pre>
    <br>
    <a href="/logout">Logout</a>
    """

# vi. Logout Route
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)