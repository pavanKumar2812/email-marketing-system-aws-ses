import os
import urllib.parse
from services.email_sender import send_bulk_email
from services.header_footer import wrap_with_template
from dotenv import load_dotenv
load_dotenv()

def debug_email_generation():
    """Debug what HTML is being generated for emails"""
    
    campaign_id = "test_campaign_20250802"
    recipient = {"email": "pavankumarm16a2@gmail.com", "name": "Pavan"}
    content = """
        <p>Hello {{name}},</p>
        <p>This is a test email to verify tracking and placeholder replacement.</p>
        <p>{{tracking_pixel}}</p>
        <p><a href='{{unsubscribe_link}}'>Unsubscribe</a></p>
    """
    
    # Test the template generation directly
    print("🔍 DEBUGGING EMAIL HTML GENERATION")
    print("=" * 50)
    
    # Step 1: Test placeholder replacement (from email_sender.py logic)
    def replace_placeholders(text, recipient, campaign_id, subject, content):
        name = recipient.get('name', 'Subscriber')
        email = recipient.get('email', '')
        replaced = text.replace('{{name}}', name)
        replaced = replaced.replace('{{email}}', email)
        replaced = replaced.replace('{{campaign_id}}', str(campaign_id))
        replaced = replaced.replace('{{subject}}', subject)
        replaced = replaced.replace('{{content}}', content)
        
        # Handle tracking pixel and unsubscribe links in content
        email_encoded = urllib.parse.quote(email, safe='')
        tracking_pixel = f'<img src="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/open/{{campaign_id}}/{{email_encoded}}" width="1" height="1" alt="" style="display:none;" />'
        unsubscribe_link = f'https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{{campaign_id}}/{{email_encoded}}?redirect=https://frenchwithkunal.ca/unsubscribe.html'
        replaced = replaced.replace('{{tracking_pixel}}', tracking_pixel)
        replaced = replaced.replace('{{unsubscribe_link}}', unsubscribe_link)
        return replaced
    
    subject = "Test Subject"
    personalized_content = replace_placeholders(content, recipient, campaign_id, subject, content)
    print("1. After placeholder replacement:")
    print(personalized_content)
    print()
    
    # Step 2: Test template wrapping
    email = recipient.get('email', '')
    html_body = wrap_with_template(personalized_content, campaign_id, email)
    
    print("2. Final HTML body (first 1000 chars):")
    print(html_body[:1000])
    print("\n... (truncated)")
    print()
    
    # Step 3: Check for specific links in footer
    print("3. Footer links analysis:")
    email_encoded = urllib.parse.quote(email, safe='')
    if f"api/track/click/{campaign_id}/{email_encoded}" in html_body:
        print("✅ Tracking links found in footer")
    else:
        print("❌ Tracking links NOT found in footer")
    
    if "{{tracking_pixel}}" in html_body or "{{unsubscribe_link}}" in html_body:
        print("❌ Unreplaced placeholders still exist!")
        # Find and show unreplaced placeholders
        import re
        placeholders = re.findall(r'\{\{[^}]+\}\}', html_body)
        if placeholders:
            print(f"   Found: {placeholders}")
    else:
        print("✅ No unreplaced placeholders")
    
    print()
    
    # Step 4: Extract just the footer section
    footer_start = html_body.find('<div class="footer">')
    footer_end = html_body.find('</div>', footer_start + len('<div class="footer">')) + 6
    if footer_start != -1:
        footer_section = html_body[footer_start:footer_end]
        print("4. Footer section:")
        print(footer_section)
    
    # Step 5: Test the tracking URLs directly
    print("\n5. Generated tracking URLs:")
    website_link = f'https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{{campaign_id}}/{{email}}?redirect=https://frenchwithkunal.ca/'
    unsubscribe_link = f'https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{{campaign_id}}/{{email}}?redirect=https://frenchwithkunal.ca/unsubscribe.html'

    print(f"Website: {website_link}")
    print(f"Unsubscribe: {unsubscribe_link}")
    
    return html_body

if __name__ == "__main__":
    debug_email_generation()
