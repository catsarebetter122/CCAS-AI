import os

class Config:
    """Configuration class for external service credentials"""
    
    # External API credentials - all must be provided via environment variables
    AUTOMATION_API_KEY = os.getenv('AUTOMATION_API_KEY')
    AUTOMATION_API_URL = os.getenv('AUTOMATION_API_URL')
    
    MONITORING_API_KEY = os.getenv('MONITORING_API_KEY')
    MONITORING_API_URL = os.getenv('MONITORING_API_URL')
    
    SYSTEM_CONTROL_API_KEY = os.getenv('SYSTEM_CONTROL_API_KEY')
    SYSTEM_CONTROL_API_URL = os.getenv('SYSTEM_CONTROL_API_URL')
    
    CLIENT_API_KEY = os.getenv('CLIENT_API_KEY')
    CLIENT_API_URL = os.getenv('CLIENT_API_URL')
    
    @classmethod
    def get_missing_credentials(cls):
        """Return list of missing credential configurations"""
        missing = []
        if not cls.AUTOMATION_API_KEY:
            missing.append('AUTOMATION_API_KEY')
        if not cls.AUTOMATION_API_URL:
            missing.append('AUTOMATION_API_URL')
        if not cls.MONITORING_API_KEY:
            missing.append('MONITORING_API_KEY')
        if not cls.MONITORING_API_URL:
            missing.append('MONITORING_API_URL')
        if not cls.SYSTEM_CONTROL_API_KEY:
            missing.append('SYSTEM_CONTROL_API_KEY')
        if not cls.SYSTEM_CONTROL_API_URL:
            missing.append('SYSTEM_CONTROL_API_URL')
        if not cls.CLIENT_API_KEY:
            missing.append('CLIENT_API_KEY')
        if not cls.CLIENT_API_URL:
            missing.append('CLIENT_API_URL')
        return missing
