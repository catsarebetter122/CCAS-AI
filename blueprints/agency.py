from flask import Blueprint, jsonify, request
from config import Config

agency_bp = Blueprint('agency', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires development platform configuration',
        'required_env_vars': ['VERCEL_API_KEY', 'REPLIT_API_KEY', 'DOCKER_REGISTRY_KEY']
    }), 400

@agency_bp.route('/app', methods=['POST'])
def generate_app():
    """POST /agency/app - Generate mobile/web application scaffolds"""
    if not getattr(Config, 'CODE_GENERATION_API_KEY', None):
        return not_configured_response('App Generation')
    
    return jsonify({
        'scaffold_status': 'NOT_CONFIGURED - Code generation service not configured',
        'output_format': 'zip + repo bootstrap'
    })

@agency_bp.route('/site', methods=['POST'])
def generate_site():
    """POST /agency/site - Generate website scaffolds"""
    if not getattr(Config, 'CODE_GENERATION_API_KEY', None):
        return not_configured_response('Website Generation')
    
    return jsonify({
        'scaffold_status': 'NOT_CONFIGURED - Website generation service not configured',
        'output_format': 'zip + repo bootstrap'
    })

@agency_bp.route('/software', methods=['POST'])
def generate_software():
    """POST /agency/software - Generate software project scaffolds"""
    if not getattr(Config, 'CODE_GENERATION_API_KEY', None):
        return not_configured_response('Software Generation')
    
    return jsonify({
        'scaffold_status': 'NOT_CONFIGURED - Software generation service not configured',
        'output_format': 'zip + repo bootstrap'
    })

@agency_bp.route('/spec', methods=['POST'])
def process_spec():
    """POST /agency/spec - Process requirements into plans and tasks"""
    if not getattr(Config, 'SPEC_PROCESSOR_API_KEY', None):
        return not_configured_response('Specification Processing')
    
    return jsonify({
        'spec_status': 'NOT_CONFIGURED - Spec processor not configured',
        'pipeline': 'requirements → plan → tasks'
    })

@agency_bp.route('/deploy', methods=['POST'])
def deploy_project():
    """POST /agency/deploy - Deploy projects to various platforms"""
    platforms_configured = []
    if getattr(Config, 'VERCEL_API_KEY', None): platforms_configured.append('Vercel')
    if getattr(Config, 'REPLIT_API_KEY', None): platforms_configured.append('Replit')
    if getattr(Config, 'DOCKER_REGISTRY_KEY', None): platforms_configured.append('Docker')
    
    if not platforms_configured:
        return not_configured_response('Project Deployment')
    
    return jsonify({
        'configured_platforms': platforms_configured,
        'deploy_status': 'Deployment adapters configured for: ' + ', '.join(platforms_configured)
    })

@agency_bp.route('/billing/usage')
def get_usage():
    """GET /agency/billing/usage - Get billing usage meters per project"""
    return jsonify({
        'billing_status': 'NOT_CONFIGURED - Usage tracking requires billing integration',
        'model': 'billing per project with usage meters'
    })

@agency_bp.route('/projects')
def list_projects():
    """GET /agency/projects - List generated projects"""
    return jsonify({
        'projects': 'NOT_CONFIGURED - Project management requires database and deployment integration'
    })