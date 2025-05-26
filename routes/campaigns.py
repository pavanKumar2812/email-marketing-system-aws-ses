from flask import Blueprint, request, jsonify
from config import db
from datetime import datetime, timezone
from utils.common import get_object_id, chunks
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
    data = request.json
    campaign_id = data.get('campaign_id')

    if not campaign_id:
        return jsonify({'error': 'Campaign ID is required'}), 400

    obj_id = get_object_id(campaign_id)
    if not obj_id:
        return jsonify({'error': 'Invalid Campaign ID'}), 400

    campaign = db.campaigns.find_one({'_id': obj_id})
    if not campaign:
        return jsonify({'error': 'Campaign not found'}), 404

    # Get all subscribed users
    subscribers = list(db.subscribers.find({'subscribed': True}))
    if not subscribers:
        return jsonify({'error': 'No active subscribers to send to'}), 400

    recipient_objs = [
        {"email": s['email'], "name": s.get("name", "Subscriber")} for s in subscribers
    ]

    BATCH_SIZE = 50  # Change as per AWS SES sending limits

    try:
        for i, batch in enumerate(chunks(recipient_objs, BATCH_SIZE)):
            print(f"Sending batch {i+1} with {len(batch)} recipients")
            send_bulk_email(
                sender='pavan@frenchwithkunal.ca',
                template_name='PavanWelcomeTemplate',
                recipients=batch
            )

        db.campaigns.update_one(
            {'_id': obj_id},
            {'$set': {'status': 'sent', 'sent_at': datetime.now(timezone.utc)}}
        )

        return jsonify({'message': f'Campaign sent in batches of {BATCH_SIZE}'}), 200

    except Exception as e:
        return jsonify({'error': f'Failed to send campaign: {str(e)}'}), 500
