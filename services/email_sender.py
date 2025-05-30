import boto3
import json
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv
import urllib.parse

redirect_url = urllib.parse.quote_plus("https://frenchwithkunal.ca/unsubscribe.html")
encoded_redirect = urllib.parse.quote_plus(redirect_url)

load_dotenv()

if not os.getenv("AWS_ACCESS_KEY_ID") or not os.getenv("AWS_SECRET_ACCESS_KEY"):
    # print("❌ AWS credentials are not set in environment variables.")
    # print(os.getenv("AWS_ACCESS_KEY_ID"))
    exit(1)

ses_client = boto3.client('ses', region_name=os.getenv("AWS_SES_REGION"))

def validate_aws_credentials():
    ses_client.get_send_quota()
    # print("✅ AWS credentials are valid.")

# ✅ Only run once to create template
def create_ses_template():
    response = ses_client.create_template(
        Template={
            'TemplateName': os.getenv("AWS_EMAIL_TEMPLATE"),
            'SubjectPart': 'French with Kunal',
            'TextPart': 'Hello {{name}},\nThanks for subscribing to Kunal\'s newsletter.',
            'HtmlPart': """
                        <!DOCTYPE html>
                        <html lang="en">
                        <head>
                            <meta charset="UTF-8">
                            <title>Email</title>
                            <style>
                                body {
                                    font-family: Arial, sans-serif;
                                    margin: 0;
                                    padding: 0;
                                    color: #333333;
                                    line-height: 1.5;
                                }
                                .email-container {
                                    max-width: 600px;
                                    margin: 0 auto;
                                    background: #ffffff;
                                }
                                .email-header {
                                    background-color: #4f46e5;
                                    padding: 20px;
                                    text-align: center;
                                }
                                .header-title {
                                    color: #ffffff;
                                    font-size: 20px;
                                    margin: 0;
                                }
                                .email-body {
                                    padding: 30px 20px;
                                }
                                .footer {
                                    padding: 15px;
                                    text-align: center;
                                    font-size: 12px;
                                    color: #777777;
                                    border-top: 1px solid #eeeeee;
                                }
                                .footer-link {
                                    color: #4f46e5;
                                    text-decoration: none;
                                }
                                .unsubscribe {
                                    color: #777777;
                                    text-decoration: underline;
                                }
                                .contact-info {
                                    margin: 8px 0;
                                    line-height: 1.4;
                                }
                                .address {
                                    font-style: normal;
                                    margin: 5px 0;
                                }
                            </style>
                        </head>
                        <body>
                            <div class="email-container">
                                <div class="email-header">
                                    <h1 class="header-title">French with Kunal</h1>
                                </div>
                                <div class="email-body">
                                    {{ content }}
                                </div>
                                <div class="footer">
                                    <p>© 2025 French with Kunal. All rights reserved.</p>
                                    <div class="address">
                                        <strong>Mississauga Branch:</strong><br>
                                        4740 Colombo Cres, Mississauga, ON L5M 7R4
                                    </div>
                                    <div class="address">
                                        <strong>Pincourt Branch:</strong><br>
                                        63 5e Avenue, Pincourt, QC J7W 5K8
                                    </div>
                                    <div class="contact-info">
                                        <strong>Phone:</strong> <a href="tel:+15813989477" class="footer-link">+1 (581) 398-9477</a><br>
                                        <strong>Email:</strong> <a href="mailto:info@frenchwithkunal.ca" class="footer-link">info@frenchwithkunal.ca</a>
                                    </div>
                                    <p>
                                        <img src="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/open/{{campaign_id}}/{{email}}" width="1" height="1" alt="" style="display:none;" />
                                        <a href="https://frenchwithkunal.ca/" class="footer-link">Website</a> | 
                                        <a href="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{{campaign_id}}/{{email}}?redirect={{redirect_url}}" class="unsubscribe">Unsubscribe</a>
                                    </p>
                                </div>
                            </div>
                        </body>
                        </html>

                    """
        }
    )

def send_bulk_email(sender: str, template_name: str, recipients: list, campaign_id: str,  content: str):
    destinations = []
    for r in recipients:
        template_data = {
            "name": r.get("name", "Subscriber"),  # SES template variable
            "campaign_id": campaign_id,
            "email": r['email'],  # Consider URL encoding if necessary
            "redirect_url": encoded_redirect,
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
        DefaultTemplateData=json.dumps({
            "content": content,
            "redirect_url": encoded_redirect
        }),
        Destinations=destinations
    )
    return response

