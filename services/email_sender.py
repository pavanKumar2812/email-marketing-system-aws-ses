import boto3
import json
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("AWS_ACCESS_KEY_ID") or not os.getenv("AWS_SECRET_ACCESS_KEY"):
    print("❌ AWS credentials are not set in environment variables.")
    print(os.getenv("AWS_ACCESS_KEY_ID"))
    exit(1)

ses_client = boto3.client('ses', region_name='eu-north-1')

def validate_aws_credentials():
    try:
        ses_client.get_send_quota()
        print("✅ AWS credentials are valid.")
    except ClientError as e:
        print("❌ AWS credentials are invalid or missing!")
        print(e.response['Error']['Message'])
        raise RuntimeError(e.response['Error']['Message'])

# ✅ Only run once to create template
def create_ses_template():
    try:
        response = ses_client.create_template(
            Template={
                'TemplateName': 'TestingEmail_ngrok',
                'SubjectPart': 'Welcome to Pavan\'s Newsletter!',
                'TextPart': 'Hello {{name}},\nThanks for subscribing to Pavan\'s newsletter.',
                'HtmlPart': """
                            <html>
                            <body style="font-family: Arial; background-color: #f4f4f4; padding: 20px;">
                                <div style="background-color: #fff; padding: 30px; border-radius: 10px;">
                                    <h2>Hello {{name}},</h2>
                                    <p>Thank you for subscribing to <strong>Pavan's Newsletter</strong>! 🎉</p>
                                    <p>Stay tuned for the latest updates and cool tech content.</p>

                                    <!-- 🔗 Click Tracker -->
                                    <p>
                                        <!-- For click tracking -->
                                        <a href="https://c053-2405-201-c04f-a868-4a1-1ce5-e9fd-836e.ngrok-free.app/track/click/{{campaign_id}}/{{email}}.png">Click here</a>
                                    </p>
                                
                                    <hr />
                                    <p style="font-size: 0.9em;">If this wasn’t you, no worries – you can ignore this email.</p>
                                </div>

                                <!-- 👁️ Open Tracking Pixel -->
                                <!-- For open tracking -->
                                <img src="https://c053-2405-201-c04f-a868-4a1-1ce5-e9fd-836e.ngrok-free.app/track/open/{{campaign_id}}/{{email}}.png" width="1" height="1" style="display:none;" />
                            </body>
                            </html>
                        """
            }
        )
        print("✅ SES email template created successfully.")
        print(response)
    except ClientError as e:
        print(f"❌ Error creating template: {e.response['Error']['Message']}")


def send_bulk_email(sender: str, template_name: str, recipients: list, campaign_id: str):
    destinations = []
    for r in recipients:
        template_data = {
            "name": r.get("name", "Subscriber"),  # SES template variable
            "campaign_id": campaign_id,
            "email": r['email']  # Consider URL encoding if necessary
        }
        destinations.append({
            "Destination": {
                "ToAddresses": [r['email']]
            },
            "ReplacementTemplateData": json.dumps(template_data)
        })

    response = ses_client.send_bulk_templated_email(
        Source=sender,
        Template=template_name,
        DefaultTemplateData='{}',
        Destinations=destinations
    )
    return response

