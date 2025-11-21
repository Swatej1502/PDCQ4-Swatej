from flask import Flask, url_for, session, redirect,render_template
from flask import request   # if you later need it
from authlib.integrations.flask_client import OAuth
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv() 

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY") 

oauth = OAuth(app)

google = oauth.register(
    "myApp",
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'},
)

def generate_design(n: int) -> str:
    S = "FORMULAQSOLUTIONS"
    L = len(S)

    # Total lines must be odd: if even, use n+1
    if n % 2 == 0:
        h = n + 1
    else:
        h = n

    mid = h // 2  # middle row index (0-based)
    width = h     # width of the diamond

    # compute left and right edge column indices for each row
    cL = [0] * h
    cR = [0] * h
    for r in range(h):
        if r <= mid:
            # upper half (including middle)
            cL[r] = mid - r
            cR[r] = mid + r
        else:
            # lower half
            d = h - 1 - r  # distance from bottom
            cL[r] = mid - d
            cR[r] = mid + d

    # Build the list of edge positions that get sequential letters
    edges_seq = []
    seen = set()

    def add_edge(r, c):
        if (r, c) not in seen:
            seen.add((r, c))
            edges_seq.append((r, c))

    # Top -> middle (left side)
    for r in range(0, mid + 1):
        add_edge(r, cL[r])

    # Middle -> bottom (left side)
    for r in range(mid + 1, h):
        add_edge(r, cL[r])

    # Bottom -> middle (right side)
    for r in range(h - 1, mid - 1, -1):
        add_edge(r, cR[r])

    # Assign sequential letters along these edges
    edge_char = {}
    idx_seq = 0
    for (r, c) in edges_seq:
        edge_char[(r, c)] = S[idx_seq % L]
        idx_seq += 1

    # handle the top->middle (right side) with skip-two indexing (0,3,6,...)
    skip_path = [(r, cR[r]) for r in range(0, mid + 1)]
    idx_skip = 0
    for (r, c) in skip_path:
        edge_char[(r, c)] = S[(idx_skip * 3) % L]
        idx_skip += 1
    result_lines = []
    # Build and print each line
    for r in range(h):
        row = [' '] * width
        Lc, Rc = cL[r], cR[r]

        # Place edge characters
        row[Lc] = edge_char[(r, Lc)]
        if Rc != Lc:
            row[Rc] = edge_char[(r, Rc)]

        # Fill the middle part between edges
        if Rc - Lc > 1:
            line_no = r + 1  # 1-based line number
            if line_no % 2 == 0:
                # Even line: fill with dashes
                for c in range(Lc + 1, Rc):
                    row[c] = '-'
            else:
                # Odd line: fill with continuous letters starting from index = line_no
                start_idx = line_no
                for i, c in enumerate(range(Lc + 1, Rc)):
                    row[c] = S[(start_idx + i) % L]

        # Append trimmed line
        result_lines.append("".join(row).rstrip())

    # Return full pattern as one string
    return "\n".join(result_lines)

@app.route('/',methods=['POST','GET'])
def homepage():
    user = session.get('user')

    # current Indian time
    india_time = datetime.now()
    india_time_str = india_time.strftime("%d-%m-%Y %I:%M %p")
    design_output = None        
    user_input_value = None    
    error = None              

    if request.method == "POST":
        # Read form input safely
        num_str = request.form.get("num_lines", "").strip()

        if not num_str:
            error = "Please enter a number."
        else:
            try:
                num = int(num_str)
                if num < 1 or num > 100:
                    error = "Number must be between 1 and 100."
                else:
                    # Call your design generator
                    design_output = generate_design(num)
                    user_input_value = num
            except ValueError:
                error = "Invalid number. Please enter an integer."

    return render_template(
        "index.html",
        user=user,
        india_time=india_time_str,
        design_output=design_output,
        user_input_value=user_input_value,
        error=error
    )
    
   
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
