import os
from dotenv import load_dotenv

load_dotenv()

# GA4 Configuration
GA4_MEASUREMENT_ID = os.getenv('GA4_MEASUREMENT_ID', '')
GA4_API_SECRET = os.getenv('GA4_API_SECRET', '')

# GTM Server-Side Configuration
GTM_SS_ENDPOINT = os.getenv('GTM_SS_ENDPOINT', '/gtm/collect')

# Server Configuration
SERVER_HOST = os.getenv('SERVER_HOST', '0.0.0.0')
# Render.com використовує PORT, інші платформи можуть використовувати SERVER_PORT
SERVER_PORT = int(os.getenv('PORT', os.getenv('SERVER_PORT', '8000')))
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

# CORS Configuration
CORS_ORIGINS = os.getenv('CORS_ORIGINS', 'http://localhost:5173,http://localhost:3000').split(',')
