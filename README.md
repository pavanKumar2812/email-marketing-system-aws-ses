# 📧 Email Marketing Campaign Backend

This is a Flask-based backend for managing email marketing campaigns, storing subscriber data, sending templated emails using AWS SES, and tracking campaign performance.

---

## 🚀 Features

- Add and retrieve email subscribers
- Create and manage email campaigns
- Send bulk templated emails via AWS SES
- Unsubscribe functionality
- Track email opens and clicks using transparent pixel tracking
- MongoDB database integration
- CORS support for frontend integration

---

## 🏗️ Tech Stack

- **Flask**: Python microframework for the REST API
- **MongoDB**: NoSQL database to store subscribers, campaigns, and events
- **AWS SES**: For sending bulk templated marketing emails
- **Pillow (PIL)**: For generating transparent 1x1 PNG pixel tracking
- **dotenv**: For managing environment variables
- **CORS**: To allow secure communication with frontend
- **Boto3**: AWS SDK for Python

---

## 📁 Project Structure

```
marketing_email/
│
├── app.py # Entry point for Flask app
├── config.py # App configuration
├── .env # Environment variables (excluded in git)
│
├── routes/ # API route handlers
│ ├── init.py
│ ├── subscribers.py
│ ├── campaigns.py
│ └── tracking.py
│
├── services/ # Business logic and external integrations
│ └── email_sender.py # Logic for sending emails with AWS SES
│
├── utils/ # Utility/helper functions
│ └── common.py
│
└── requirements.txt # Project dependencies
```
---

## 🛠️ Environment Variables (.env)

Create a `.env` file in the root directory and include the following:

```env
FRONTEND_URL = http://localhost:3000
MONGO_USERNAME = your_username
MONGO_PASS = your_password
MONGO_DB_NAME = email_marketing_db

AWS_ACCESS_KEY_ID = your_aws_access_key
AWS_SECRET_ACCESS_KEY = your_aws_secret
SES_SENDER_EMAIL = your_verified_ses_sender@example.com
```

⚠️ Make sure your SES sender email is verified in the AWS SES console.

---

## 🔌 API Endpoints

| Method | Endpoint                         | Description                        |
| ------ | -------------------------------- | ---------------------------------- |
| GET    | `/api/subscribers`               | Get all subscribers                |
| GET    | `/api/subscribers/<subscriber_id>` | Get a specific subscriber by ID.|
| POST   | `/api/subscribers`               | Add a new subscriber               |
| POST   | `/api/campaigns`                 | Create a new email campaign        |
| GET    | `/api/campaigns`                 | List all email campaigns           |
| POST   | `/api/send`                      | Send a campaign to all subscribers |
| POST   | `/api/unsubscribe`               | Unsubscribe an email address       |
| GET    | `/track/open/<campaign_id>.png`  | Track email open event             |
| GET    | `/track/click/<campaign_id>.png` | Track email click event            |

---

## 📧 Setting Up AWS SES to Send Bulk Emails

Follow these steps to configure and use AWS SES (Simple Email Service) with this project.

1. Create and Verify an Identity in AWS SES

    Option A: Verify a Sender Email
    ```
    Go to AWS SES Console.
    Navigate to SES > Verified Identities.
    ```
*   Click “Create Identity”, choose Email address, and input the email you’ll send from.

*   Click the verification link sent to that email.

    **Option B** (Recommended): Verify a Domain
    Ideal if you want to send from multiple addresses under a domain (e.g., no-reply@yourdomain.com).

*   SES will generate DNS (SPF/DKIM) records to add to your domain registrar (like GoDaddy or Namecheap).

*   Wait until domain status becomes “verified”.

2. Request Production Access

    AWS SES starts in sandbox mode by default:

3. Create IAM Credentials
    ```
    Go to IAM > Users > Add User.
    ```
    *   Enable Programmatic Access.
    *   Attach policy: AmazonSESFullAccess.
    *   Save the generated Access Key ID and Secret Access Key.
---
## ▶️ Running the App

```bash
# (Recommended) Create a virtual environment 
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py
```

## 📦 Deploying

1.  To deploy this app:
2.  Set environment variables in your hosting platform (e.g., Railway, Heroku, Render).
3.  Ensure the MongoDB and AWS credentials are secured properly.
