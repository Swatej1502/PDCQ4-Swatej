from flask import Flask, url_for, session, redirect,render_template
from flask import request   # if you later need it
from authlib.integrations.flask_client import OAuth
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv() 

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_secret_change_me") 

oauth = OAuth(app)

google = oauth.register(
    "myApp",
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'},
)


@app.route('/')
def homepage():
    user = session.get('user')

    # current Indian time
    india_time = datetime.now()
    india_time_str = india_time.strftime("%d-%m-%Y %I:%M %p")
    
    return render_template("index.html", user=user, india_time=india_time_str)

   
@app.route('/login')
def login():
    redirect_uri = url_for('authorize', _external=True)
    return google.authorize_redirect(redirect_uri)


@app.route('/authorize')
def authorize():
    # Get token from Google
    token = google.authorize_access_token()

    # Get user data directly from ID token
    userinfo = token.get("userinfo")

    # Check email verification
    if not userinfo.get("email_verified"):
        return "Email not verified", 400

    session['user'] = {
        "name": userinfo["name"],
        "email": userinfo["email"],
        "picture": userinfo["picture"]
    }
    return redirect(url_for('homepage'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('homepage'))


if __name__ == '__main__':
    app.run(debug=True)
