import os
from twilio.rest import Client

from django.core.mail import send_mail
from django.conf import settings

def send_sms(user_code, phone_number):
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    from_number = os.environ.get('TWILIO_FROM_NUMBER')

    if not account_sid or not auth_token or not from_number:
        raise RuntimeError('Twilio environment variables are not configured.')

    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body=f'Your verification code is {user_code}',
        from_=from_number,
        to=f'{phone_number}'
    )

    print(message.sid)

def send_email(code, recipient_email='sawbeen52@gmail.com'):
    subject = 'Expense Tracker - Verification Code' 
    message = f'Your verification code is {code}'
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [recipient_email]

    try:
        send_mail(
            subject,
            message,
            from_email,
            recipient_list,
            fail_silently=False
        )

        print('Email sent to:', recipient_list)
    except Exception as e:
        print(f'Error sending email: {e}')
