from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import os

app = FastAPI(title="Email Service")

load_dotenv()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContactMessege(BaseModel):
    name: str = None
    emailId: str = None
    subject: str = None
    message: str = None


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/contact")
def contact_form(msg: ContactMessege):
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart

    name = msg.name
    email = msg.emailId
    subj = msg.subject
    mesge = msg.message
    
    try:
        print("Sending Email..")
        sender_email = os.getenv("MAIL_USERNAME")
        sender_pass = os.getenv("MAIL_PASSWORD")
        receiver_email = os.getenv("MAIL_USERNAME")

        if (sender_email==None or sender_pass==None):
            print("Email Credentials not Found..")
        
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = subj
        message["Reply-To"] = email

        body = f"""
                You have received a new messege through the portfolio contact form !

                Name: {name}
                Email: {email}
                Subject: {subj}

                Message:
                {mesge}
            """
        
        message.attach(MIMEText(body,"plain"))

        # send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_pass)
            server.send_message(message)
        
        return {"status": "success", "message": "Email sent successfully"}

    except Exception as e:
        print("Failed to send email : {e}")
