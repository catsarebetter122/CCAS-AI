from flask import Blueprint, render_template, jsonify
from services.system_monitor import SystemMonitor
from services.external_api import ExternalAPIService
from config import Config

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
def dashboard():
    """Admin dashboard with real-time system controls"""
    return render_template('admin/dashboard.html')

@admin_bp.route('/system-status')
def system_status():
    """Get real system status - no mock data"""
    missing_creds = Config.get_missing_credentials()
    if missing_creds:
        return jsonify({
            'error': 'Configuration required',
            'message': f'Please configure the following credentials: {", ".join(missing_creds)}',
            'missing_credentials': missing_creds
        }), 400
    
    try:
        monitor = SystemMonitor()
        status = monitor.get_system_status()
        return jsonify(status)
    except Exception as e:
        return jsonify({
            'error': 'System monitoring unavailable',
            'message': f'Unable to fetch system status: {str(e)}'
        }), 500

@admin_bp.route('/automation-controls')
def automation_controls():
    """Get automation platform controls - real data only"""
    if not Config.AUTOMATION_API_KEY or not Config.AUTOMATION_API_URL:
        return jsonify({
            'error': 'Automation service not configured',
            'message': 'Please configure AUTOMATION_API_KEY and AUTOMATION_API_URL environment variables'
        }), 400
    
    try:
        api_service = ExternalAPIService()
        controls = api_service.get_automation_controls()
        return jsonify(controls)
    except Exception as e:
        return jsonify({
            'error': 'Automation controls unavailable',
            'message': f'Unable to fetch automation controls: {str(e)}'
        }), 500

@admin_bp.route('/execute-command', methods=['POST'])
def execute_command():
    """Execute real system commands - no simulation"""
    if not Config.SYSTEM_CONTROL_API_KEY or not Config.SYSTEM_CONTROL_API_URL:
        return jsonify({
            'error': 'System control service not configured',
            'message': 'Please configure SYSTEM_CONTROL_API_KEY and SYSTEM_CONTROL_API_URL environment variables'
        }), 400
    
    try:
        api_service = ExternalAPIService()
        result = api_service.execute_system_command()
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'error': 'Command execution failed',
            'message': f'Unable to execute command: {str(e)}'
        }), 500
