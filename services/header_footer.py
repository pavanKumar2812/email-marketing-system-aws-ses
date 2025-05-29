# header_footer.py

HEADER = """
<div class="email-header">
    <h1 class="header-title">French with Kunal</h1>
</div>
"""

FOOTER = """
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
        <a href="https://frenchwithkunal.ca/" class="footer-link">Website</a> | 
        <a href="https://marketing-python-app-d83476355f55.herokuapp.com/track/click/{campaign_id}/{recipient_email}?redirect=https://frenchwithkunal.ca" class="unsubscribe">Unsubscribe</a>
    </p>
</div>
"""

STYLE = """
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
"""

def wrap_with_template(html_content: str) -> str:
        return f"""<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>French with Kunal</title>
    {STYLE}
</head>
<body>
    <div class="email-container">
        {HEADER}
        <div class="email-body">
            {html_content}
        </div>
        {FOOTER}
    </div>
</body>
</html>
"""