from flask import Blueprint, request, jsonify
from config import db
from datetime import datetime, timezone
from utils.common import get_object_id

subscribers_bp = Blueprint("subscribers", __name__)

@subscribers_bp.route('/api/subscribers', methods=['POST'])
def add_subscriber():
    data = request.json
    email = data.get('email')
    name = data.get('name', '')

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    try:
        result = db.subscribers.insert_one({
            'email': email,
            'name': name,
            'subscribed': True
        })
        return jsonify({'message': 'Subscriber added', 'subscriber_id': str(result.inserted_id)}), 201
    except Exception as e:
        if 'duplicate key error' in str(e):
            return jsonify({'error': 'Subscriber already exists'}), 400
        return jsonify({'error': 'Failed to add subscriber'}), 500

@subscribers_bp.route('/api/subscribers', methods=['GET'])
def get_subscribers():
    subscribers = []
    for sub in db.subscribers.find():
        sub['_id'] = str(sub['_id'])
        subscribers.append(sub)
    return jsonify(subscribers)

@subscribers_bp.route('/api/subscribers/<subscriber_id>', methods=['GET'])
def get_single_subscriber(subscriber_id):
    obj_id = get_object_id(subscriber_id)
    if not obj_id:
        return jsonify({'error': 'Invalid subscriber ID'}), 400

    subscriber = db.subscribers.find_one({'_id': obj_id})
    if not subscriber:
        return jsonify({'error': 'Subscriber not found'}), 404

    subscriber['_id'] = str(subscriber['_id'])
    return jsonify(subscriber)

@subscribers_bp.route('/api/unsubscribe', methods=['POST'])
def unsubscribe():
    data = request.json
    email = data.get('email')

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    result = db.subscribers.update_one(
        {'email': email, 'subscribed': True},
        {
            '$set': {
                'subscribed': False,
                'unsubscribed_at': datetime.now(timezone.utc)
            }
        }
    )

    if result.matched_count == 0:
        return jsonify({'error': 'Subscriber not found or already unsubscribed'}), 404

    return jsonify({'message': f'{email} has been unsubscribed successfully'}), 200
