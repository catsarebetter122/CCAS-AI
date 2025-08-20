from flask import Blueprint, jsonify, request
from config import Config

copywriting_bp = Blueprint('copywriting', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires copywriting AI configuration',
        'required_env_vars': ['COPYWRITING_AI_API_KEY', 'BRAND_ANALYSIS_API_KEY']
    }), 400

@copywriting_bp.route('/landing', methods=['POST'])
def generate_landing():
    """POST /copy/landing - Generate landing page copy"""
    if not getattr(Config, 'COPYWRITING_AI_API_KEY', None):
        return not_configured_response('Landing Page Copywriting')
    
    return jsonify({
        'copy_status': 'NOT_CONFIGURED - Copywriting AI not configured',
        'features': ['tone control', 'brand alignment', 'conversion optimization']
    })

@copywriting_bp.route('/email', methods=['POST'])
def generate_email():
    """POST /copy/email - Generate email marketing copy"""
    if not getattr(Config, 'COPYWRITING_AI_API_KEY', None):
        return not_configured_response('Email Copywriting')
    
    return jsonify({
        'copy_status': 'NOT_CONFIGURED - Email copywriting service not configured',
        'features': ['subject lines', 'body content', 'CTA optimization']
    })

@copywriting_bp.route('/ad', methods=['POST'])
def generate_ad():
    """POST /copy/ad - Generate advertising copy"""
    if not getattr(Config, 'COPYWRITING_AI_API_KEY', None):
        return not_configured_response('Ad Copywriting')
    
    return jsonify({
        'copy_status': 'NOT_CONFIGURED - Ad copywriting service not configured',
        'features': ['platform optimization', 'A/B testing variants', 'audience targeting']
    })

@copywriting_bp.route('/seo-brief', methods=['POST'])
def generate_seo_brief():
    """POST /copy/seo-brief - Generate SEO content briefs"""
    if not getattr(Config, 'SEO_API_KEY', None):
        return not_configured_response('SEO Brief Generation')
    
    return jsonify({
        'brief_status': 'NOT_CONFIGURED - SEO service not configured',
        'features': ['keyword research', 'content strategy', 'optimization guidelines']
    })

@copywriting_bp.route('/review', methods=['POST'])
def review_copy():
    """POST /copy/review - Review and optimize copy"""
    if not getattr(Config, 'COPY_REVIEW_API_KEY', None):
        return not_configured_response('Copy Review Workflow')
    
    return jsonify({
        'review_status': 'NOT_CONFIGURED - Copy review service not configured',
        'workflow': ['automated analysis', 'tone adjustment', 'brand compliance']
    })

@copywriting_bp.route('/brand/analyze', methods=['POST'])
def analyze_brand():
    """POST /copy/brand/analyze - Analyze brand voice and tone"""
    if not getattr(Config, 'BRAND_ANALYSIS_API_KEY', None):
        return not_configured_response('Brand Analysis')
    
    return jsonify({
        'analysis_status': 'NOT_CONFIGURED - Brand analysis service not configured',
        'features': ['voice extraction', 'tone mapping', 'style guidelines']
    })

@copywriting_bp.route('/templates')
def get_templates():
    """GET /copy/templates - Get copywriting templates"""
    return jsonify({
        'templates_status': 'NOT_CONFIGURED - Template library requires configuration',
        'types': ['landing pages', 'emails', 'ads', 'SEO briefs']
    })