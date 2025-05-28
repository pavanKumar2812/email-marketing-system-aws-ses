from flask import Blueprint, request, jsonify
from services.email_sender import send_bulk_email  
from utils.common import get_collection  # Assuming you have this helper
from bson.json_util import dumps

email_bp = Blueprint('email', __name__, url_prefix='/api')

@email_bp.route('/collections/<collection_name>/send/<campaign_id>/<int:batch_size>', methods=['POST'])
def send_emails(collection_name, campaign_id, batch_size):
    # print(f"Received request to send emails from collection '{collection_name}' with campaign ID '{campaign_id}' and batch size {batch_size}")
    try:
        collection = get_collection(collection_name)
        if not collection:
            return jsonify({"error": "Collection not found"}), 404

        # Fetch recipients (simplified version)
        recipients = list(collection.find(
                            {"isSubscribed": True},
                            {"_id": 0, "email": 1, "name": 1}
                        ).limit(batch_size))
        # print(recipients)

        if not recipients:
            return jsonify({"error": "No recipients found"}), 400

        # Replace with your verified sender
        sender = "pavan@frenchwithkunal.ca"

        # SES template name
        template_name = "TestingEmail_ngrok"

        # print(f"Sending emails to {len(recipients)} recipients from collection '{collection_name}'")
        # return jsonify({
        #     "status": "success",
        #     "message": f"Emails sent to {len(recipients)} recipients"
        # }), 200
        
        # Send emails
        response = send_bulk_email(sender=sender, template_name=template_name, recipients=recipients, campaign_id=campaign_id)

        return jsonify({
            "status": "success",
            "message": f"Emails sent to {len(recipients)} recipients",
            "ses_response": response
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500