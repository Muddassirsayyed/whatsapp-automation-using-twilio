"""
what is twilio 
it give the facility to connect with whatsapp api 
its client class help us to send messages directly 


after that we need "datetime" module
for the message send time scheduling 


"time" module
this module is use for to give time delay in a continous work
"""

"""
now how we write the code 

first break the code into some steps

1 - twilio client setup

2 - user inputs 

3 - Scheduling logic (like message kab or kitne baje bhejna hai)

4 - send message  using twilio api
"""


# step -1 install required libraries 

from twilio.rest import Client     # client is use for sending whatsapp message
from datetime import datetime, timedelta           # "datetime" imported to manage the date and time  and "delta" is used for the time difference (like today is date 1 and we have to send the message on date 2 so this use there) 
import time            # from this time we are giving delay in message 


# step 2 - twilio credentials

account_sid = 'AC7bbb7ef9afec516a174ac7609bd5af9e'
auth_token = '48b76dea051ae46b37ba218f72d7aea7'

client = Client(account_sid,auth_token)   # this is used for twilio authintication

# step - 3 define send message function  

def send_whatsapp_message(reciepient_number,message_body) :
    try:
        message = Client.messages.create(
            from_= 'whatsapp:+14155238886',
            body = message_body,
            to = f'whatsapp:{reciepient_number}' 
        )
        print(f'Message sent successfully! Message SID {message.sid}')
    except Exception as e:
        print('an Error occured')

# step 4 - user inputs

name = input('Enter Your Name: ')
recipient_number = input('Enter the recipient whatsapp number with country code(+91,+1,+14,etc): ')
message_body = input(f'Enter The Message Which you want to sent to {name}: ')

# step 5 - Date time and calculate delay

date_str = input('Enter the date to send the message (YYYY-MM-DD): ')
time_str = input('Enter the time to send the message (HH:MM in 24 Hour Format): ')


# datetime  (this is used to handle the datetime )
scheduled_datetime = datetime.strptime(f'{date_str} {time_str}', "%Y-%m-%d %H:%M") # fullform of strptime is string parss time  it convert string format to date time format
current_datetime = datetime.now()

# calculate delay

time_difference = scheduled_datetime - current_datetime
delay_seconds = time_difference.total_seconds()

if delay_seconds <= 0 :
    print('The specified time is in the past.Please Enter The future date and time: ')
else:
    print(f'Message scheduled to be sent to {name} at {scheduled_datetime}.')

    # wait until the schedule time
    time.sleep(delay_seconds)    # 1000 sec wait

    # send the message
    send_whatsapp_message(recipient_number,message_body)