# scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
import requests
import atexit
import logging
import os
from dotenv import load_dotenv

load_dotenv()

CAMPAIGN_ID = os.getenv("CAMPAIGN_ID")
API_URL = os.getenv("API_URL")

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

scheduler = BackgroundScheduler()

def send_weekly_campaign():
    try:
        payload = {"campaign_id": CAMPAIGN_ID}
        response = requests.post(API_URL, json=payload)
        logging.info(f"[Scheduler] Sent campaign: {response.status_code}, Response: {response.json()}")
    except Exception as e:
        logging.error(f"[Scheduler Error] {e}")

def start_scheduler():
    scheduler.add_job(
        func=send_weekly_campaign,
        trigger='cron',
        day_of_week='mon',
        hour=10,
        minute=0,
        id='weekly_campaign_job',
        replace_existing=True
    )
    scheduler.start()
    logging.info("APScheduler started. Weekly campaign job scheduled.")

    # Register scheduler shutdown when app exits
    atexit.register(lambda: scheduler.shutdown(wait=False))
