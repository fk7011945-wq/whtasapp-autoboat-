from twilio.rest import Client 
from datetime import datetime
import time 

# Twilio credentials (KEEP SECRET)
account_sid = 'AC240472885db0eb9906d0368f94a0673a' 
auth_token =  'bfefd75b6a5851c8ca1400aa341cc12e'
client = Client(account_sid, auth_token)

# Message send function
def send_whatsapp_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_='whatsapp:+14155238886',
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f'Message sent successfully! SID: {message.sid}')
    except Exception as e:
        print('Error:', e)

# User input
name = input('Enter recipient name: ')
recipient_number = input('Enter WhatsApp number: ')
message_body = input(f'Enter message for {name}: ')

# Date & time input
date_str = input('Enter date (YYYY-MM-DD): ')
time_str = input('Enter time (HH:MM 24-hour format): ')

# Combine datetime
schedule_datetime = datetime.strptime(
    f'{date_str} {time_str}', 

    "%Y-%m-%d %H:%M"
)
current_datetime = datetime.now()

# Calculate delay
time_difference = schedule_datetime - current_datetime
delay_second = time_difference.total_seconds()

if delay_second <= 0:
    print('Time is in the past. Enter future time.')
else:
    print(f'Message will be sent to {name} at {schedule_datetime}')
    
    time.sleep(delay_second)
    send_whatsapp_message(recipient_number, message_body)