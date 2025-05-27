from flask import Blueprint, request, jsonify
from config import db
from datetime import datetime, timezone
from utils.common import get_object_id, chunks, get_campaign_or_dummy, get_recipients
import os
from services.email_sender import send_bulk_email

campaigns_bp = Blueprint("campaigns", __name__)

# POST: Create a new campaign
@campaigns_bp.route('/api/campaigns', methods=['POST'])
def create_campaign():
    data = request.json
    name = data.get('name')
    subject = data.get('subject')
    content = data.get('content')

    if not all([name, subject, content]):
        return jsonify({'error': 'Name, subject and content are required'}), 400

    campaign = {
        'name': name,
        'subject': subject,
        'content': content,
        'created_at': datetime.now(timezone.utc),
        'status': 'draft'  # draft, sending, sent
    }

    result = db.campaigns.insert_one(campaign)
    return jsonify({'message': 'Campaign created', 'campaign_id': str(result.inserted_id)}), 201

# GET: Retrieve all campaigns
@campaigns_bp.route('/api/campaigns', methods=['GET'])
def get_campaigns():
    campaigns = []
    for doc in db.campaigns.find():
        doc['_id'] = str(doc['_id'])
        campaigns.append(doc)
    return jsonify(campaigns)

# POST: Send a campaign email to all subscribers
@campaigns_bp.route('/api/send', methods=["POST"])
def send_campaign():
    data = request.get_json(silent=True)
    campaign_id = data.get('campaign_id') if data else None

    if not campaign_id:
        return jsonify({'error': 'Campaign ID is required'}), 400

    # Attempt to retrieve the campaign from the database.
    # If not found or an error occurs, return an appropriate error message.
    campaign, error = get_campaign_or_dummy(campaign_id)
    if error:
        return jsonify({'error': error}), 400

    # Retrieve the list of active recipients/subscribers.
    # If no recipients are found, return an error.
    subscribers = get_recipients()
    if not subscribers:
        return jsonify({'error': 'No active subscribers to send to'}), 400

    # Create a list of recipient objects with email and name.
    recipient_objs = [{"email": s['email'], "name": s.get("name", "Subscriber")} for s in subscribers]

    # Debug output (keep this line for local debugging)
    print("Recipients:", len(subscribers))
    print("Campaign subject:", campaign["subject"])
    print("Campaign content:", campaign["content"])
    
    # Return a success message indicating emails are prepared.
    return jsonify({'message': f'Emails prepared for {len(subscribers)} recipients'}), 200 

    # ================================
    # UNCOMMENT THE BELOW CODE WHEN TESTING WITH AWS SES
    # ================================

    # BATCH_SIZE = 50  # Number of emails to send per batch

    # try:
    #     for i, batch in enumerate(chunks(recipient_objs, BATCH_SIZE)):
    #         print(f"Sending batch {i + 1} with {len(batch)} recipients")
    #         send_bulk_email(
    #             sender='pavan@frenchwithkunal.ca',
    #             template_name='TestingEmail_ngrok',
    #             recipients=batch,
    #             campaign_id=campaign_id
    #         )

    #     # Update the campaign's status after all emails are sent
    #     obj_id = get_object_id(campaign_id)  # Converts campaign ID to DB ObjectId
    #     db.campaigns.update_one(
    #         {'_id': obj_id},
    #         {'$set': {'status': 'sent', 'sent_at': datetime.now(timezone.utc)}}
    #     )

    #     return jsonify({'message': f'Campaign sent in batches of {BATCH_SIZE}'}), 200

    # except Exception as e:
    #     # Handle any errors that occur during the sending process
    #     return jsonify({'error': f'Failed to send campaign: {str(e)}'}), 500
