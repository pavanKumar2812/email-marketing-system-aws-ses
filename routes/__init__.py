# routes/__init__.py

from flask import Blueprint

from .subscribers import subscribers_bp
from .campaigns import campaigns_bp
from .tracking import tracking_bp
from .create_ses_template import ses_template_bp
from .diagnostics import diagnostics_bp

def register_routes(app):
    app.register_blueprint(subscribers_bp)
    app.register_blueprint(campaigns_bp)
    app.register_blueprint(tracking_bp)
    app.register_blueprint(ses_template_bp)
    app.register_blueprint(diagnostics_bp)
