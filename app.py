from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key in production

# Email configuration
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', 'True').lower() in ['true', 'on', '1']
app.config['MAIL_USE_SSL'] = os.environ.get('MAIL_USE_SSL', 'False').lower() in ['true', 'on', '1']
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_DEFAULT_SENDER')

mail = Mail(app)

# Database setup
DATABASE = 'leads.db'

def init_db():
    """Initialize the database with a leads table"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            message TEXT,
            submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def save_lead(name, email, phone, message):
    """Save lead information to the database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO leads (name, email, phone, message)
        VALUES (?, ?, ?, ?)
    ''', (name, email, phone, message))
    
    conn.commit()
    conn.close()

def get_all_leads():
    """Retrieve all leads from the database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM leads ORDER BY submission_date DESC')
    leads = cursor.fetchall()
    
    conn.close()
    return leads

@app.route('/')
def index():
    """Main landing page"""
    return render_template('index.html')

def send_lead_email(name, email, phone, message):
    """Send an email notification about the new lead"""
    try:
        msg = Message(
            subject="New Lead Submission",
            recipients=[os.environ.get('NOTIFICATION_EMAIL', 'admin@example.com')],  # Change this to your desired email
            body=f"""
            New lead submission received:

            Name: {name}
            Email: {email}
            Phone: {phone or 'Not provided'}
            Message: {message or 'Not provided'}

            Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
        )
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False


@app.route('/submit_form', methods=['POST'])
def submit_form():
    """Handle form submissions"""
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    message = request.form.get('message')
    
    # Basic validation
    if not name or not email:
        flash('Name and email are required!', 'error')
        return redirect(url_for('index'))
    
    try:
        save_lead(name, email, phone, message)
        
        # Send email notification
        email_sent = send_lead_email(name, email, phone, message)
        if not email_sent:
            flash('Lead saved, but failed to send notification email.', 'warning')
        else:
            flash('Thank you for your interest! We will contact you soon.', 'success')
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/admin')  # Simple admin page to view leads
def admin():
    """Admin page to view all leads (in a real app, add authentication!)"""
    leads = get_all_leads()
    return render_template('admin.html', leads=leads)

if __name__ == '__main__':
    init_db()  # Initialize database on startup
    print("Database initialized!")
    app.run(debug=True, host='0.0.0.0', port=5000)