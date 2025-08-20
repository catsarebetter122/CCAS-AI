import requests
import logging
from config import Config

class ExternalAPIService:
    """Service for interacting with external APIs - NO mock data"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def _make_request(self, url, headers=None, params=None):
        """Make authenticated request to external API"""
        try:
            response = requests.get(url, headers=headers, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            self.logger.error(f"API request failed: {str(e)}")
            raise
    
    def get_automation_controls(self):
        """Fetch real automation controls from external service"""
        if not Config.AUTOMATION_API_KEY or not Config.AUTOMATION_API_URL:
            raise ValueError("Automation API credentials not configured")
        
        headers = {
            'Authorization': f'Bearer {Config.AUTOMATION_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        return self._make_request(Config.AUTOMATION_API_URL, headers=headers)
    
    def get_client_data(self):
        """Fetch real client data from external service"""
        if not Config.CLIENT_API_KEY or not Config.CLIENT_API_URL:
            raise ValueError("Client API credentials not configured")
        
        headers = {
            'Authorization': f'Bearer {Config.CLIENT_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        return self._make_request(Config.CLIENT_API_URL, headers=headers)
    
    def get_integration_status(self):
        """Get real integration status from monitoring service"""
        if not Config.MONITORING_API_KEY or not Config.MONITORING_API_URL:
            raise ValueError("Monitoring API credentials not configured")
        
        headers = {
            'Authorization': f'Bearer {Config.MONITORING_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        return self._make_request(Config.MONITORING_API_URL, headers=headers)
    
    def execute_system_command(self):
        """Execute real system command via external API"""
        if not Config.SYSTEM_CONTROL_API_KEY or not Config.SYSTEM_CONTROL_API_URL:
            raise ValueError("System control API credentials not configured")
        
        headers = {
            'Authorization': f'Bearer {Config.SYSTEM_CONTROL_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        return self._make_request(Config.SYSTEM_CONTROL_API_URL, headers=headers)
    
    def fetch_real_time_data(self):
        """Fetch real-time data from all configured services"""
        data = {}
        
        if Config.AUTOMATION_API_KEY and Config.AUTOMATION_API_URL:
            try:
                data['automation'] = self.get_automation_controls()
            except Exception as e:
                data['automation'] = {'error': str(e)}
        
        if Config.CLIENT_API_KEY and Config.CLIENT_API_URL:
            try:
                data['client'] = self.get_client_data()
            except Exception as e:
                data['client'] = {'error': str(e)}
        
        return data
    
    def get_service_health(self):
        """Check health of external services"""
        health_status = {}
        
        services = [
            ('automation', Config.AUTOMATION_API_URL, Config.AUTOMATION_API_KEY),
            ('monitoring', Config.MONITORING_API_URL, Config.MONITORING_API_KEY),
            ('system_control', Config.SYSTEM_CONTROL_API_URL, Config.SYSTEM_CONTROL_API_KEY),
            ('client', Config.CLIENT_API_URL, Config.CLIENT_API_KEY)
        ]
        
        for service_name, url, api_key in services:
            if url and api_key:
                try:
                    response = requests.get(f"{url}/health", timeout=10)
                    health_status[service_name] = {
                        'status': 'healthy' if response.status_code == 200 else 'unhealthy',
                        'response_code': response.status_code
                    }
                except Exception as e:
                    health_status[service_name] = {
                        'status': 'unreachable',
                        'error': str(e)
                    }
            else:
                health_status[service_name] = {
                    'status': 'not_configured',
                    'error': 'API credentials not provided'
                }
        
        return health_status
    
    def get_campus_structure(self):
        """Get campus navigation structure from external service"""
        if not Config.AUTOMATION_API_KEY or not Config.AUTOMATION_API_URL:
            raise ValueError("Campus structure API not configured")
        
        headers = {
            'Authorization': f'Bearer {Config.AUTOMATION_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        # Attempt to fetch campus structure from automation API
        campus_endpoint = f"{Config.AUTOMATION_API_URL}/campus/structure"
        return self._make_request(campus_endpoint, headers=headers)
