"""
Following functions help send the daily list of shows to email list

Notes:
	Password was generated with the help of the following video:
	https://www.youtube.com/watch?v=rpmfDHCyPbo&ab_channel=AccountechTrainingandSolutions

	Succesful email delivery:
	https://tonyteaches.tech/send-email-from-python/
"""

###
# Libraries
###
# from email.message import EmailMessage
# # from django.core.mail import EmailMessage
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from os.path import basename
# from envelope import Envelope
# from pathlib import Path
import smtplib, ssl
from email import message


###
# Global Variables
###
TO = "comediemnyc@gmail.com"
FROM = "comediemnyc@gmail.com"
SUBJECT = "Today's Comedy Shows in NYC!"
PORT = 465

def send(
	path,
	TO=TO,
	FROM=FROM,
	SUBJECT=SUBJECT
	):

	# password = input("Type your gmail password and press enter:")
	PASSWORD = "veesbvxlbvjormwy"

	# Create a secure SSL context
	CONTEXT = ssl.create_default_context()
	CONTENT = "HI"

	# Message
	msg = MIMEMultipart()
	msg["From"] = FROM
	msg["To"] = TO
	msg["Subject"]= SUBJECT
	body = MIMEText(CONTENT, "plain")
	msg.attach(body)

	# Attach file
	filename = path.split("/")[-1]
	part = None
	with open(path, "r") as f:
		part = MIMEApplication(f.read(), Name=basename(filename))
		part["Content-Disposition"] = "attachment; filename='{}'".format(basename(filename))
	msg.attach(part)

	# Server
	s = smtplib.SMTP_SSL("smtp.gmail.com", PORT) # need to use SMTP_SSL
	s.ehlo()
	s.login(FROM, PASSWORD)
	# s.sendmail(FROM, TO, body)
	s.send_message(msg, from_addr=FROM, to_addrs=[TO])
	s.quit()
	print("Success. Email(s) sent.")