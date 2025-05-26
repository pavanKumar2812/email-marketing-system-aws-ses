from flask import Blueprint, send_file
from config import db
from datetime import datetime, timezone
from PIL import Image
import io

tracking_bp = Blueprint("tracking", __name__)

# Route to track email opens using a 1x1 transparent PNG
@tracking_bp.route('/track/open/<campaign_id>.png')
def track_open(campaign_id):
    db.events.insert_one({
        'campaign_id': campaign_id,
        'event': 'open',
        'timestamp': datetime.now(timezone.utc),
    })

    # Create a 1x1 transparent PNG image
    img = Image.new('RGBA', (1, 1), (255, 255, 255, 0))
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype='image/png')

# Route to track clicks (even though .png, it's just a signal endpoint)
@tracking_bp.route('/track/click/<campaign_id>.png')
def track_click(campaign_id):
    db.events.insert_one({
        'campaign_id': campaign_id,
        'event': 'click',
        'timestamp': datetime.now(timezone.utc),
    })
    return ('', 204)  # Empty response, no content