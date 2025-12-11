# Company Landing Page Backend

A simple Python Flask backend for a company landing page with form data collection and email notifications.

## Features

- Responsive landing page with contact form
- Form data stored in SQLite database
- Email notifications sent for each form submission
- Admin panel to view all submissions
- Input validation

## Requirements

- Python 3.7+
- Flask
- Flask-Mail
- SQLite

## Installation and Setup

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up email configuration:
   - Copy `.env.example` to `.env`
   - Update the email settings in `.env` with your own:
     - `MAIL_USERNAME`: Your SMTP email address
     - `MAIL_PASSWORD`: Your SMTP password (for Gmail, use App Passwords)
     - `NOTIFICATION_EMAIL`: The email address where you want to receive form submissions

4. Run the application:
   ```bash
   python app.py
   ```

5. Access the application:
   - Main site: http://localhost:5000
   - Admin panel: http://localhost:5000/admin

## Email Configuration

For Gmail users:
1. Enable 2-factor authentication on your Google account
2. Generate an App Password (not your regular password)
3. Use the App Password in the MAIL_PASSWORD field
4. Make sure less secure app access is disabled (as Gmail now requires App Passwords)

Other SMTP providers can be configured by changing:
- `MAIL_SERVER`: Your SMTP server (e.g., smtp.outlook.com)
- `MAIL_PORT`: Port number (usually 587 for TLS)
- `MAIL_USE_TLS` or `MAIL_USE_SSL`: Security protocol

## Data Storage

All form submissions are stored in a local SQLite database (`leads.db`) with the following fields:
- ID
- Name
- Email
- Phone
- Message
- Submission date

## GitHub Integration

To push this project to GitHub:
1. Create a new repository on GitHub
2. Initialize git in your project directory:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Company landing page backend with email notifications"
   git remote add origin <your-github-repo-url>
   git branch -M main
   git push -u origin main
   ```
   
Note: Make sure to add `.env` to `.gitignore` to keep your credentials secure:
```
.env
__pycache__/
*.pyc
```

## License

MIT License