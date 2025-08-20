from flask import Blueprint, jsonify, request
from config import Config

automation_bp = Blueprint('automation', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires automation workflow configuration',
        'required_env_vars': ['CELERY_BROKER_URL', 'WORKFLOW_ENGINE_API_KEY']
    }), 400

@automation_bp.route('/blueprints', methods=['GET'])
def list_blueprints():
    """GET /other/blueprints - List automation blueprints"""
    if not getattr(Config, 'WORKFLOW_ENGINE_API_KEY', None):
        return not_configured_response('Automation Blueprints')
    
    return jsonify({
        'blueprints_status': 'NOT_CONFIGURED - Workflow engine not configured',
        'schema': 'JSON schema with steps, connectors, secrets mapping'
    })

@automation_bp.route('/blueprints', methods=['POST'])
def create_blueprint():
    """POST /other/blueprints - Create automation blueprint"""
    if not getattr(Config, 'WORKFLOW_ENGINE_API_KEY', None):
        return not_configured_response('Blueprint Creation')
    
    return jsonify({
        'creation_status': 'NOT_CONFIGURED - Blueprint creation service not configured',
        'schema_support': 'steps, connectors, secrets mapping'
    })

@automation_bp.route('/run', methods=['POST'])
def run_blueprint():
    """POST /other/run - Execute blueprint as Celery DAG"""
    if not getattr(Config, 'CELERY_BROKER_URL', None):
        return not_configured_response('Blueprint Execution')
    
    return jsonify({
        'execution_status': 'NOT_CONFIGURED - Celery task queue not configured',
        'execution_model': 'Celery DAG (Directed Acyclic Graph)'
    })

@automation_bp.route('/logs')
def get_logs():
    """GET /other/logs - Get automation execution logs"""
    if not getattr(Config, 'LOGGING_SERVICE_URL', None):
        return not_configured_response('Automation Logs')
    
    return jsonify({
        'logs_status': 'NOT_CONFIGURED - Logging service not configured',
        'features': ['real-time streaming', 'execution tracking', 'error reporting']
    })

@automation_bp.route('/workflows')
def list_workflows():
    """GET /automation/workflows - List active workflows"""
    return jsonify({
        'workflows_status': 'NOT_CONFIGURED - Workflow management requires Celery configuration',
        'supported_types': ['sequential', 'parallel', 'conditional', 'loop']
    })

@automation_bp.route('/connectors')
def list_connectors():
    """GET /automation/connectors - List available connectors"""
    return jsonify({
        'connectors_status': 'NOT_CONFIGURED - Connector registry requires configuration',
        'categories': ['APIs', 'Databases', 'File Systems', 'Messaging', 'Cloud Services']
    })

@automation_bp.route('/status/<job_id>')
def get_job_status(job_id):
    """GET /automation/status/{job_id} - Get job execution status"""
    if not getattr(Config, 'CELERY_BROKER_URL', None):
        return not_configured_response('Job Status Tracking')
    
    return jsonify({
        'job_id': job_id,
        'status': 'NOT_CONFIGURED - Job tracking requires Celery configuration'
    })