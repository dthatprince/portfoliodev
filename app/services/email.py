import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings
import logging

logger = logging.getLogger(__name__)


def send_verification_email(email: str, token: str):
    """Send verification email to user"""
    try:
        verification_link = f"http://localhost:8000/auth/verify-email/{token}"
        
        subject = f"Verify your email - {settings.APP_NAME}"
        html_content = f"""
        <html>
            <body>
                <h2>Welcome to {settings.APP_NAME}!</h2>
                <p>Thank you for signing up. Please verify your email address by clicking the link below:</p>
                <p><a href="{verification_link}">Verify Email</a></p>
                <p>Or copy and paste this link in your browser:</p>
                <p>{verification_link}</p>
                <p>This link will expire in 24 hours.</p>
                <br>
                <p>If you didn't create an account, please ignore this email.</p>
            </body>
        </html>
        """
        
        if settings.SMTP_USER and settings.SMTP_PASSWORD:
            send_email(email, subject, html_content)
        else:
            logger.info(f"Verification link for {email}: {verification_link}")
            print(f"\\n{'='*80}")
            print(f"VERIFICATION EMAIL")
            print(f"To: {email}")
            print(f"Link: {verification_link}")
            print(f"{'='*80}\\n")
    
    except Exception as e:
        logger.error(f"Error sending verification email: {str(e)}")


def send_email(to_email: str, subject: str, html_content: str):
    """Send email via SMTP"""
    try:
        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = settings.SMTP_FROM_EMAIL or settings.SMTP_USER
        message["To"] = to_email
        
        html_part = MIMEText(html_content, "html")
        message.attach(html_part)
        
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.sendmail(message["From"], to_email, message.as_string())
        
        logger.info(f"Email sent successfully to {to_email}")
    
    except Exception as e:
        logger.error(f"Error sending email to {to_email}: {str(e)}")
        raise