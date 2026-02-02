"""
Обробка подій від GTM Server-Side container
"""
import json
import logging
from typing import Dict, Any, Optional
import httpx
from config import GA4_MEASUREMENT_ID, GA4_API_SECRET

logger = logging.getLogger(__name__)

# Зберігаємо події для тестування
events_log = []


def log_event(event_data: Dict[str, Any], source: str = 'gtm') -> None:
    """
    Логує подію для аналізу
    """
    log_entry = {
        'timestamp': event_data.get('timestamp'),
        'event_name': event_data.get('event_name'),
        'source': source,
        'data': event_data
    }
    events_log.append(log_entry)
    logger.info(f"Event logged: {event_data.get('event_name')} from {source}")


def validate_event(event_data: Dict[str, Any]) -> bool:
    """
    Валідує структуру події
    """
    required_fields = ['event_name']
    return all(field in event_data for field in required_fields)


def send_to_ga4(event_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Відправляє подію до GA4 через Measurement Protocol
    """
    if not GA4_MEASUREMENT_ID or not GA4_API_SECRET:
        logger.warning("GA4 credentials not configured, skipping GA4 send")
        return None

    try:
        # Формуємо URL для GA4 Measurement Protocol
        url = f"https://www.google-analytics.com/mp/collect"
        
        # Підготовка даних для GA4
        payload = {
            'client_id': event_data.get('client_id', 'test_client'),
            'events': [{
                'name': event_data.get('event_name'),
                'params': {k: v for k, v in event_data.items() if k not in ['event_name', 'client_id']}
            }]
        }

        params = {
            'measurement_id': GA4_MEASUREMENT_ID,
            'api_secret': GA4_API_SECRET
        }

        # Відправка до GA4
        with httpx.Client() as client:
            response = client.post(url, params=params, json=payload, timeout=5.0)
            response.raise_for_status()
            
        logger.info(f"Event sent to GA4: {event_data.get('event_name')}")
        return {'status': 'success', 'sent_to_ga4': True}
        
    except Exception as e:
        logger.error(f"Error sending to GA4: {str(e)}")
        return {'status': 'error', 'error': str(e)}


def process_gtm_event(event_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Обробляє подію від GTM Server-Side
    """
    # Валідація
    if not validate_event(event_data):
        return {'status': 'error', 'message': 'Invalid event data'}

    # Логування
    log_event(event_data, source='gtm')

    # Відправка до GA4 (якщо налаштовано)
    ga4_result = send_to_ga4(event_data)

    return {
        'status': 'success',
        'event_name': event_data.get('event_name'),
        'ga4_result': ga4_result
    }


def get_events_log(limit: int = 100) -> list:
    """
    Повертає лог подій для тестування
    """
    return events_log[-limit:]


def clear_events_log() -> None:
    """
    Очищає лог подій
    """
    global events_log
    events_log = []
