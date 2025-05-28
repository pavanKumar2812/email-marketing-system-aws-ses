
def extract_emails_from_collection(collection):
    emails = set()
    for doc in collection.find():
        # Standardize keys to handle inconsistencies
        email = doc.get("email") or doc.get("Email")
        is_sub = doc.get("isSubscribed", False) or doc.get("isSusbscribed", False)

        if email and is_sub:
            emails.add(email.lower())
    return emails
