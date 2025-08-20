from flask import Blueprint, render_template, jsonify
from services.external_api import ExternalAPIService
from config import Config

client_bp = Blueprint('client', __name__)

@client_bp.route('/')
def dashboard():
    """Client dashboard with external service integrations"""
    return render_template('client/dashboard.html')

@client_bp.route('/client-data')
def client_data():
    """Get real client data from external services"""
    if not Config.CLIENT_API_KEY or not Config.CLIENT_API_URL:
        return jsonify({
            'error': 'Client service not configured',
            'message': 'Please configure CLIENT_API_KEY and CLIENT_API_URL environment variables'
        }), 400
    
    try:
        api_service = ExternalAPIService()
        data = api_service.get_client_data()
        return jsonify(data)
    except Exception as e:
        return jsonify({
            'error': 'Client data unavailable',
            'message': f'Unable to fetch client data: {str(e)}'
        }), 500

@client_bp.route('/external-integrations')
def external_integrations():
    """Get status of external service integrations"""
    missing_creds = Config.get_missing_credentials()
    if missing_creds:
        return jsonify({
            'error': 'External services not configured',
            'message': f'Please configure the following credentials: {", ".join(missing_creds)}',
            'missing_credentials': missing_creds
        }), 400
    
    try:
        api_service = ExternalAPIService()
        integrations = api_service.get_integration_status()
        return jsonify(integrations)
    except Exception as e:
        return jsonify({
            'error': 'Integration status unavailable',
            'message': f'Unable to fetch integration status: {str(e)}'
        }), 500
