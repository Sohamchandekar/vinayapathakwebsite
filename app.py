from flask import Flask, render_template, request, redirect, url_for, flash
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this to a random string in production
app_password = "ogbn fowq zcyp johj"

# Email configuration
EMAIL_ADDRESS = 'vinayapthk@gmail.com'
EMAIL_PASSWORD = 'lfkk tlsu jvas rdyx'  # App password from Gmail (spaces removed!)
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587


# Route for home page
@app.route('/')
def index():
    return render_template('index.html', page_title="Home")


# Route for resume page
@app.route('/resume')
def resume():
    # Education timeline data
    education = [
        {
            'degree': 'Master of Finance',
            'institution': 'University of Mumbai',
            'period': '2019 - 2021',
            'description': 'Focused on financial analysis, investment strategies, and portfolio management.'
        },
        {
            'degree': 'Bachelor of Commerce - Accounting & Finance',
            'institution': 'University of Mumbai',
            'period': '2016 - 2018',
            'description': '''This degree provided a comprehensive foundation in financial principles, accounting practices, and economic theories. The curriculum covered key areas such as financial and management accounting, corporate finance, taxation, business law, and financial markets. With a minor in economics, I gained valuable insights into economic factors influencing business decisions. The program combined theoretical knowledge with practical skills, preparing me for diverse roles in finance, accounting, and related fields.'''
        },

        {
            'degree': 'Higher Secondary Education',
            'institution': 'South Indian Education Society',
            'period': '2014 - 2016',
            'description': 'Specialized in finance and accounting with a minor in economics.'
        }
    ]

    # Work experience timeline data
    experience = [
        {
            'position': 'Senior Associate',
            'company': 'Envision Next LLP',
            'period': 'June 2023 - Present',
            'description': '''As a Senior Associate in the Accounts and Finance Department, I specialize in Real Estate Compliance and End-to-End Client Management. My role centers around managing the financial aspects of developers' projects, ensuring the accuracy and validity of their financial data.<br>
                <strong>Key Responsibilities:</strong><br>
                <ul>
                    <li><strong>Form 3 Preparation:</strong> Lead the preparation and submission of Form 3 for developers, ensuring compliance with regulatory standards.</li>
                    <li><strong>Financial Management:</strong> Oversee the financial health of projects, validating monetary figures and providing insights for informed decision-making.</li>
                    <li><strong>Tax Optimization:</strong> Strategically optimize clients' taxation portfolios, ensuring efficient tax planning and compliance.</li>
                    <li><strong>Tax Filing:</strong> Manage general tax filing processes, ensuring timely and accurate submissions to regulatory authorities.</li>
                </ul>
                With a strong focus on delivering exceptional service, I am dedicated to helping clients navigate the complexities of finance and taxation in the real estate sector.'''
        },

        {
            'position': 'Article Trainee',
            'company': 'S. S Desai & Associates',
            'period': 'Sept 2021 - Feb 2023',
            'description': '''Developed expertise in GST & TDS return filing, tax audits, trust audits, and internal audits.<br>
            <strong>Key Responsibilities:</strong><br>
            <ul>
                <li>Managed RERA compliance and annual filings.</li>
                <li>Skilled in drafting detailed project reports.</li>
                <li>Independently handled company tax filings and MCA compliances.</li>
            </ul>'''
        }
    ]

    # Skills data
    skills = [
        {'name': 'Financial Analysis', 'level': 50},
        {'name': 'Excel & Financial Modeling', 'level': 95},
        {'name': 'Risk Assessment', 'level': 85},
        {'name': 'Investment Management', 'level': 80},
        {'name': 'Financial Reporting', 'level': 90},
        {'name': 'Auditing', 'level': 85}
    ]

    return render_template('resume.html', page_title="Resume",
                           education=education, experience=experience, skills=skills)


# Route for contact page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        # Send the email
        try:
            send_email(name, email, subject, message)
            flash(f'Thank you {name}, your message has been received! I will contact you soon.', 'success')
        except Exception as e:
            flash('Sorry, there was an error sending your message. Please try again later or email me directly.', 'error')
            print(f"Error sending email: {str(e)}")

        return redirect(url_for('contact'))

    return render_template('contact.html', page_title="Contact")


# Optional: Function to actually send emails
def send_email(name, email, subject, message):
    """
    Send email using Gmail SMTP server
    """
    # Create the email message
    msg = EmailMessage()

    # Email body with contact details
    email_body = f"""
    New Contact Form Submission
    ===========================

    Name: {name}
    Email: {email}
    Subject: {subject}

    Message:
    {message}

    ---
    This message was sent from your portfolio contact form.
    Reply to: {email}
    """

    msg.set_content(email_body)
    msg['Subject'] = f"Portfolio Contact: {subject}"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = EMAIL_ADDRESS
    msg['Reply-To'] = email

    # Send the email
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
            smtp.starttls()  # Secure the connection
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
        return True
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        raise


if __name__ == '__main__':
    app.run(debug=True)

