from flask import Flask
from datetime import datetime

app = Flask(__name__)

# ---------------------------
# Routes
# ---------------------------

@app.route("/")
def home():
    """Show open/closed based on server time (9 AM – 6 PM)."""
    now = datetime.now()
    current_hour = now.hour
    if 9 <= current_hour < 18:
        status = "<b>We are open!</b>"
    else:
        status = "<b>Closed</b>"
    return f"""
    <html>
    <head><title>Business Hours</title></head>
    <body>
        <h1>Business Hours</h1>
        <p>Current Server Time: {now.strftime('%H:%M:%S')}</p>
        <hr>
        <p>Status: {status}</p>
        <p><a href='/contact'>Contact Us</a></p>
    </body>
    </html>
    """

@app.route("/contact")
def contact():
    """Return contact info in HTML."""
    return """
    <html>
    <head><title>Contact Us</title></head>
    <body>
        <h1>Contact Information</h1>
        <p>Email: <b>support@mybusiness.com</b></p>
        <p>Phone: <b>+91-98765-43210</b></p>
        <hr>
        <p><a href='/'>Back to Home</a></p>
    </body>
    </html>
    """

# ---------------------------
# Entrypoint
# ---------------------------
if __name__ == "__main__":
    # Run in debug mode (helps see errors instantly)
    app.run(debug=False)
