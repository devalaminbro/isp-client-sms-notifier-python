# 📲 ISP Client SMS Notification System

![Language](https://img.shields.io/badge/Language-Python%203.9+-blue)
![Integration](https://img.shields.io/badge/Integration-REST%20API-orange)
![Use Case](https://img.shields.io/badge/Use%20Case-Billing%20%26%20Alerts-green)

## 📖 Overview
Communication is key in the ISP business. Sending manual payment reminders or outage alerts to 2,000+ subscribers is inefficient and prone to human error.

This repository contains a **Python-based Notification Engine** that integrates with any standard Bulk SMS Gateway (REST API). It is designed to automate:
- 💰 **Billing Reminders:** "Your bill for January is due."
- 🛠 **Maintenance Alerts:** "Server maintenance scheduled tonight at 3 AM."
- ✅ **Payment Confirmations:** "We received your payment of 500 BDT."

## 🛠 Features
- **Bulk Broadcast:** Sends 1000+ SMS in seconds using multi-threading.
- **Dynamic Variables:** Personalizes messages (e.g., "Hi `{{Name}}`, your ID `{{UserID}}` expires soon").
- **Delivery Logging:** Tracks success/failed status in a log file.
- **API Agnostic:** Works with Twilio, Nexmo, or any local SMS Gateway via customizable headers.

## 🚀 Setup & Deployment

### 1. Prerequisites
- Python 3.x installed on your server or local machine.
- `requests` library (`pip install requests`).
- An active API Key from your SMS Provider.

### 2. Configuration
Open `sms_engine.py` and update the `SMS_GATEWAY_URL` and `API_KEY`.

```python
API_URL = "[https://api.sms-provider.com/v3/send](https://api.sms-provider.com/v3/send)"
API_KEY = "your-secret-api-key"

3. Running the Script
Prepare a clients.csv file (Format: Name,Mobile,DueAmount) and run:
python3 sms_engine.py

⚠️ Data Privacy Note
Ensure you comply with local regulations (GDPR / BTRC) when handling customer phone numbers. This script creates local logs for auditing purposes.

Author: Sheikh Alamin Santo
Cloud Infrastructure Specialist & DevOps Engineer
