```python
import requests
import csv
import time
import logging

# ============================================================
# ISP Bulk SMS Automation Engine
# Author: Sheikh Alamin Santo
# Date: 2026-01-21
# Description: Handles API handshake and bulk dispatch logic
# ============================================================

# --- Configuration Section ---
# Replace with your actual SMS Gateway Endpoint
API_URL = "https://api.example-sms.com/send"
API_KEY = "XYZ-SECURE-TOKEN-123"
SENDER_ID = "ISP_ALERT"

# Logging Config (Crucial for auditing failed deliveries)
logging.basicConfig(
    filename='sms_delivery.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def send_sms(mobile_number, message_body):
    """
    Dispatches a single SMS via HTTP POST Request.
    Retries logic can be added here if the gateway times out.
    """
    payload = {
        'api_key': API_KEY,
        'senderid': SENDER_ID,
        'number': mobile_number,
        'message': message_body
    }
    
    try:
        # Timeout set to 5s to prevent hanging on slow networks
        response = requests.post(API_URL, data=payload, timeout=5)
        
        if response.status_code == 200:
            logging.info(f"SUCCESS: Sent to {mobile_number}")
            return True
        else:
            logging.error(f"FAILED: Gateway returned {response.status_code} for {mobile_number}")
            return False

    except requests.exceptions.RequestException as e:
        logging.error(f"NETWORK ERROR: Could not connect to gateway. {e}")
        return False

def broadcast_billing_reminders():
    """
    Reads client list from CSV and initiates broadcast.
    Simulating a CSV structure: [Name, Mobile, Amount]
    """
    # Mock data for demonstration purposes
    clients = [
        {"name": "John Doe", "mobile": "8801700000001", "due": "1000"},
        {"name": "Jane Smith", "mobile": "8801700000002", "due": "500"},
        # In production, this list comes from a database query or CSV read
    ]

    print(f"[+] Starting Broadcast to {len(clients)} clients...")

    for client in clients:
        msg = f"Hello {client['name']}, your internet bill of {client['due']} BDT is pending. Please pay by 5th to avoid disconnection."
        
        print(f" -> Sending to {client['mobile']}...")
        send_sms(client['mobile'], msg)
        
        # Sleep to avoid hitting API rate limits (Throttling)
        time.sleep(0.5)

    print("[+] Broadcast Completed. Check 'sms_delivery.log' for details.")

if __name__ == "__main__":
    broadcast_billing_reminders()
