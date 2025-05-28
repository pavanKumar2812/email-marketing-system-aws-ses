import boto3
import json
import os
from botocore.exceptions import ClientError

# Load AWS credentials and SES sender email from environment variables
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
SES_SENDER_EMAIL = os.getenv("SES_SENDER_EMAIL")

if not AWS_ACCESS_KEY_ID or not AWS_SECRET_ACCESS_KEY or not SES_SENDER_EMAIL:
    print("❌ AWS credentials or SES sender email not set in environment variables.")
    exit(1)

# Initialize SES client for Europe (Stockholm) region
ses_client = boto3.client(
    'ses',
    region_name='eu-north-1',
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY
)

def validate_aws_credentials():
    try:
        quota = ses_client.get_send_quota()
        print("✅ AWS credentials are valid.")
        print(f"Send quota: {quota}")
    except ClientError as e:
        print("❌ AWS credentials are invalid or missing!")
        print(e.response['Error']['Message'])
        exit(1)

def create_ses_template():
    try:
        response = ses_client.create_template(
            Template={
                'TemplateName': 'PavanWelcomeTemplate',
                'SubjectPart': 'Welcome to Pavan\'s Newsletter!',
                'TextPart': 'Hello {{name}},\nThanks for subscribing to Pavan\'s newsletter.',
                'HtmlPart': """
                <html>
                <body style="font-family: Arial; background-color: #f4f4f4; padding: 20px;">
                    <div style="background-color: #fff; padding: 30px; border-radius: 10px;">
                        <h2>Hello {{name}},</h2>
                        <p>Thank you for subscribing to <strong>Pavan's Newsletter</strong>! 🎉</p>
                        <p>Stay tuned for the latest updates and cool tech content.</p>
                        <hr />
                        <p style="font-size: 0.9em;">If this wasn’t you, no worries – you can ignore this email.</p>
                    </div>
                </body>
                </html>
                """
            }
        )
        print("✅ SES email template created successfully.")
    except ClientError as e:
        if e.response['Error']['Code'] == 'TemplateNameAlreadyExists':
            print("ℹ️ Template already exists.")
        else:
            print(f"❌ Error creating template: {e.response['Error']['Message']}")
            exit(1)


def send_test_email():
    try:
        response = ses_client.send_templated_email(
            Source=SES_SENDER_EMAIL,
            Destination={
                'ToAddresses': [SES_SENDER_EMAIL]  # Sending test email to self
            },
            Template='PavanWelcomeTemplate',
            TemplateData=json.dumps({"name": "TestUser"})
        )
        print("✅ Test email sent successfully!")
        print(response)
    except ClientError as e:
        print(f"❌ SES Error sending test email: {e.response['Error']['Message']}")
        exit(1)

if __name__ == "__main__":
    validate_aws_credentials()
    create_ses_template()
    send_test_email()

