#!/usr/bin/env python3
"""
Test script to verify that email links are now working correctly.
This script tests the template generation with tracking links.
"""

from services.header_footer import wrap_with_template

def test_email_links():
    """Test that email template generates working links"""
    
    # Test data
    test_content = "<p>Hello {{name}}, this is a test email!</p>"
    test_campaign_id = "test_campaign_123"
    test_email = "test@example.com"
    
    # Generate email HTML
    html_output = wrap_with_template(test_content, test_campaign_id, test_email)
    
    # Check if tracking links are properly generated
    expected_website_link = f"https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{test_campaign_id}/{test_email}?redirect=https://frenchwithkunal.ca/"
    expected_unsubscribe_link = f"https://marketing-python-app-d83476355f55.herokuapp.com/api/track/click/{test_campaign_id}/{test_email}?redirect=https://frenchwithkunal.ca/unsubscribe.html"
    expected_tracking_pixel = f'<img src="https://marketing-python-app-d83476355f55.herokuapp.com/api/track/open/{test_campaign_id}/{test_email}" width="1" height="1" alt="" style="display:none;" />'
    
    print("🔍 Testing Email Link Generation...")
    print(f"Campaign ID: {test_campaign_id}")
    print(f"Recipient Email: {test_email}")
    print()
    
    # Test website link
    if expected_website_link in html_output:
        print("✅ Website tracking link: WORKING")
    else:
        print("❌ Website tracking link: FAILED")
        print(f"Expected: {expected_website_link}")
    
    # Test unsubscribe link  
    if expected_unsubscribe_link in html_output:
        print("✅ Unsubscribe tracking link: WORKING")
    else:
        print("❌ Unsubscribe tracking link: FAILED")
        print(f"Expected: {expected_unsubscribe_link}")
    
    # Test tracking pixel
    if expected_tracking_pixel in html_output:
        print("✅ Tracking pixel: WORKING")
    else:
        print("❌ Tracking pixel: FAILED")
        print(f"Expected: {expected_tracking_pixel}")
    
    print()
    print("📧 Generated Email Sample:")
    print("=" * 50)
    
    # Extract just the footer section for display
    footer_start = html_output.find('<div class="footer">')
    footer_end = html_output.find('</div>', footer_start) + 6
    if footer_start != -1:
        footer_section = html_output[footer_start:footer_end]
        print(footer_section)
    else:
        print("Footer section not found")
    
    print("=" * 50)
    
    # Test fallback behavior (no tracking)
    print("\n🔄 Testing Fallback Links (No Tracking)...")
    fallback_html = wrap_with_template(test_content)
    
    if "https://frenchwithkunal.ca/" in fallback_html and "api/track" not in fallback_html:
        print("✅ Fallback direct links: WORKING")
    else:
        print("❌ Fallback direct links: FAILED")
    
    return html_output

if __name__ == "__main__":
    test_email_links()
