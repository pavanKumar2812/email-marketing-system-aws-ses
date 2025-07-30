import boto3
import json
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv
import urllib.parse
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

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
            'SubjectPart': '{{subject}}',
            'TextPart': 'Hello {{name}},\nThanks for subscribing to Kunal\'s newsletter.',
            'HtmlPart': """
                        <!DOCTYPE html>
                        <html lang="en">
                        <head>
                            <meta charset="UTF-8">
                            <meta name="viewport" content="width=device-width, initial-scale=1.0">
                            <title>French with Kunal - Your Daily Dose of French!</title>
                            <style>
                                /* Global Styles */
                                body {
                                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                                    margin: 0;
                                    padding: 0;
                                    background-color: #f4f7f6; /* Light gray background for the whole email */
                                    color: #333333;
                                    line-height: 1.6;
                                    -webkit-text-size-adjust: 100%;
                                    -ms-text-size-adjust: 100%;
                                }

                                table {
                                    border-collapse: collapse;
                                    mso-table-lspace: 0pt;
                                    mso-table-rspace: 0pt;
                                }

                                img {
                                    -ms-interpolation-mode: bicubic;
                                }

                                a {
                                    text-decoration: none;
                                    color: #4f46e5;
                                }

                                /* Email Container */
                                .email-container {
                                    max-width: 600px;
                                    margin: 20px auto;
                                    background: #ffffff;
                                    border-radius: 8px; /* Slightly rounded corners for the main container */
                                    overflow: hidden;
                                    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08); /* Soft shadow */
                                }

                                /* Header */
                                .email-header {
                                    background-color: #343a40; /* Changed to a dark gray for a neutral, modern look */
                                    padding: 15px 20px; /* Reduced padding for a smaller header */
                                    text-align: center;
                                    color: #ffffff;
                                    border-top-left-radius: 8px;
                                    border-top-right-radius: 8px;
                                }

                                .header-title {
                                    font-size: 22px; /* Smaller font size for the title */
                                    font-weight: 600; /* Slightly less bold */
                                    margin: 0;
                                    letter-spacing: 0.3px;
                                }

                                /* Body Content */
                                .email-body {
                                    padding: 30px;
                                }

                                .email-body p {
                                    margin-bottom: 15px;
                                    font-size: 16px;
                                }

                                /* Footer */
                                .footer {
                                    padding: 10px 15px; /* Further reduced padding for a much smaller footer */
                                    text-align: center;
                                    font-size: 11px; /* Even smaller font size for the footer text */
                                    color: #aaaaaa; /* Even lighter gray color for the text */
                                    border-top: 1px solid #e8e8e8; /* Even lighter border */
                                    background-color: #f8f8f8; /* Even lighter background for footer */
                                    border-bottom-left-radius: 8px;
                                    border-bottom-right-radius: 8px;
                                }

                                .footer p {
                                    margin: 0 0 4px 0; /* Further reduced margin */
                                }

                                .footer-link {
                                    color: #888888; /* More subtle link color */
                                    text-decoration: none;
                                }

                                .footer-link:hover {
                                    text-decoration: underline;
                                    color: #4f46e5; /* Retain brand color on hover */
                                }

                                .address {
                                    font-style: normal;
                                    margin: 2px 0; /* Further reduced margin */
                                    line-height: 1.2; /* Even tighter line height */
                                }

                                .contact-info {
                                    margin: 6px 0; /* Further reduced margin */
                                }

                                .contact-info a {
                                    color: #888888; /* Keep contact info links subtle */
                                }

                                .contact-info a:hover {
                                    color: #4f46e5;
                                }

                                .unsubscribe {
                                    color: #888888;
                                    text-decoration: underline;
                                }

                                .unsubscribe:hover {
                                    color: #4f46e5;
                                }

                                /* Responsive Styles */
                                @media only screen and (max-width: 620px) {
                                    .email-container {
                                        margin: 0 !important;
                                        border-radius: 0 !important;
                                        box-shadow: none !important;
                                    }
                                    .email-header, .footer {
                                        border-radius: 0 !important;
                                    }
                                    .email-body {
                                        padding: 20px !important;
                                    }
                                    .header-title {
                                        font-size: 20px !important; /* Adjusted for mobile */
                                    }
                                    .footer {
                                        padding: 8px 10px !important; /* Even further reduced for mobile */
                                        font-size: 10px !important; /* Smallest text for mobile */
                                    }
                                }
                            </style>
                        </head>
                        <body>
                            <div class="email-container">
                                <div class="email-header">
                                    <h1 class="header-title">French with Kunal</h1>
                                </div>
                                <div class="email-body">
                                    <!-- Dynamic Content Area -->
                                    {{ content }}
                                    <!-- End Dynamic Content Area -->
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
                                        <!-- Placeholder for tracking pixel for preview purposes -->
                                        <img src="https://placehold.co/1x1/ffffff/ffffff?text=" width="1" height="1" alt="" style="display:none;" />
                                        <a href="https://frenchwithkunal.ca/" class="footer-link">Website</a> |
                                        <!-- Placeholder for unsubscribe link for preview purposes -->
                                        <a href="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{{campaign_id}}/{{email}}?redirect={{redirect_url}}" class="unsubscribe">Unsubscribe</a>
                                    </p>
                                </div>
                            </div>
                        </body>
                        </html>


                    """
        }
    )

# def send_bulk_email(sender: str, template_name: str, recipients: list, campaign_id: str, content: str, subject: str, attachment=None):
#     """
#     Send bulk emails with optional PDF attachment.
#     If attachment is provided, individual emails are sent instead of bulk templated emails.
#     """
#     if attachment:
#         # Send individual emails with attachment
#         return send_individual_emails_with_attachment(sender, recipients, campaign_id, content, subject, attachment)
#     else:
#         # Use bulk templated email (no attachments)
#         destinations = []
#         for r in recipients:
#             template_data = {
#                 "name": r.get("name", "Subscriber"),
#                 "campaign_id": campaign_id,
#                 "email": r['email'],
#                 "redirect_url": encoded_redirect,
#                 "subject": subject
#             }
#             destinations.append({
#                 "Destination": {
#                     "ToAddresses": [r['email']]
#                 },
#                 "ReplacementTemplateData": json.dumps(template_data)
#             })

#         response = ses_client.send_bulk_templated_email(
#             Source=sender,
#             Template=template_name,
#             DefaultTemplateData=json.dumps({
#                 "content": content,
#                 "redirect_url": encoded_redirect,
#                 "subject": subject
#             }),
#             Destinations=destinations
#         )
#         return response

def send_bulk_email(sender: str, template_name: str, recipients: list, campaign_id: str, content: str, subject: str, attachment=None):
    """
    Send bulk emails with optional PDF attachment.
    If attachment is provided, individual emails are sent instead of bulk templated emails.
    """
    if attachment:
        # Send individual emails with attachment
        return send_individual_emails_with_attachment(sender, recipients, campaign_id, content, subject, attachment)
    else:
        # Use bulk templated email (no attachments)
        destinations = []
        for r in recipients:
            template_data = {
                "name": r.get("name", "Subscriber"),
                "campaign_id": campaign_id,
                "email": r['email'],
                "redirect_url": encoded_redirect,
                "subject": subject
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
                "redirect_url": encoded_redirect,
                "subject": subject
            }),
            Destinations=destinations
        )

        # Summarize the SES response
        sent_count = 0
        failed_count = 0
        errors = []
        status_list = response.get("Status", [])
        for status in status_list:
            if status.get("Status") == "Success":
                sent_count += 1
            else:
                failed_count += 1
                errors.append(status)
        return {
            "errors": errors,
            "failed_count": failed_count,
            "sent_count": sent_count
        }

def send_individual_emails_with_attachment(sender: str, recipients: list, campaign_id: str, content: str, subject: str, attachment: dict):
    """
    Send individual emails with PDF attachment using raw email.
    """
    sent_count = 0
    failed_count = 0
    errors = []
    
    for recipient in recipients:
        try:
            # Create the email message
            msg = MIMEMultipart()
            msg['From'] = sender
            msg['To'] = recipient['email']
            msg['Subject'] = subject
            
            # Create HTML body with template styling
            html_body = f"""
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <title>Email</title>
                <style>
                    body {{
                        font-family: Arial, sans-serif;
                        margin: 0;
                        padding: 0;
                        color: #333333;
                        line-height: 1.5;
                    }}
                    .email-container {{
                        max-width: 600px;
                        margin: 0 auto;
                        background: #ffffff;
                    }}
                    .email-header {{
                        background-color: #4f46e5;
                        padding: 20px;
                        text-align: center;
                    }}
                    .header-title {{
                        color: #ffffff;
                        font-size: 20px;
                        margin: 0;
                    }}
                    .email-body {{
                        padding: 30px 20px;
                    }}
                    .footer {{
                        padding: 15px;
                        text-align: center;
                        font-size: 12px;
                        color: #777777;
                        border-top: 1px solid #eeeeee;
                    }}
                    .footer-link {{
                        color: #4f46e5;
                        text-decoration: none;
                    }}
                    .unsubscribe {{
                        color: #777777;
                        text-decoration: underline;
                    }}
                    .contact-info {{
                        margin: 8px 0;
                        line-height: 1.4;
                    }}
                    .address {{
                        font-style: normal;
                        margin: 5px 0;
                    }}
                </style>
            </head>
            <body>
                <div class="email-container">
                    <div class="email-header">
                        <h1 class="header-title">French with Kunal</h1>
                    </div>
                    <div class="email-body">
                        {content}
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
                            <img src="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/open/{campaign_id}/{recipient['email']}" width="1" height="1" alt="" style="display:none;" />
                            <a href="https://frenchwithkunal.ca/" class="footer-link">Website</a> | 
                            <a href="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{campaign_id}/{recipient['email']}?redirect={encoded_redirect}" class="unsubscribe">Unsubscribe</a>
                        </p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Attach HTML body
            msg.attach(MIMEText(html_body, 'html'))
            
            # Attach PDF if provided
            if attachment and attachment.get('content'):
                pdf_data = base64.b64decode(attachment['content'])
                pdf_attachment = MIMEApplication(pdf_data, _subtype='pdf')
                pdf_attachment.add_header('Content-Disposition', 'attachment', filename=attachment['filename'])
                msg.attach(pdf_attachment)
            
            # Send the email
            response = ses_client.send_raw_email(
                Source=sender,
                Destinations=[recipient['email']],
                RawMessage={'Data': msg.as_string()}
            )
            sent_count += 1
            
        except Exception as e:
            failed_count += 1
            errors.append(f"Failed to send to {recipient['email']}: {str(e)}")
    
    return {
        'sent_count': sent_count,
        'failed_count': failed_count,
        'errors': errors
    }

