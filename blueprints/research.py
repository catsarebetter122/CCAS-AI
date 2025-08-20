from flask import Blueprint, jsonify, request
from config import Config

research_bp = Blueprint('research', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires research database configuration',
        'required_env_vars': ['SEMANTIC_SCHOLAR_API_KEY', 'CROSSREF_API_KEY', 'ARXIV_API_KEY']
    }), 400

@research_bp.route('/query', methods=['POST'])
def research_query():
    """POST /research/query - Deep literature research planning"""
    adapters_configured = []
    if getattr(Config, 'SEMANTIC_SCHOLAR_API_KEY', None): adapters_configured.append('Semantic Scholar')
    if getattr(Config, 'CROSSREF_API_KEY', None): adapters_configured.append('CrossRef')
    if getattr(Config, 'ARXIV_API_KEY', None): adapters_configured.append('ArXiv')
    
    if not adapters_configured:
        return not_configured_response('Literature Research')
    
    return jsonify({
        'configured_adapters': adapters_configured,
        'query_status': 'Research adapters configured for: ' + ', '.join(adapters_configured),
        'pipeline': 'deep literature plan → retrievers/adapters'
    })

@research_bp.route('/report', methods=['POST'])
def generate_report():
    """POST /research/report - Generate structured research reports"""
    if not getattr(Config, 'REPORT_GENERATOR_API_KEY', None):
        return not_configured_response('Research Report Generation')
    
    return jsonify({
        'report_status': 'NOT_CONFIGURED - Report generator not configured',
        'output_formats': ['PDF', 'HTML'],
        'features': ['citations', 'notebook store']
    })

@research_bp.route('/citations')
def get_citations():
    """GET /research/citations - Manage research citations"""
    return jsonify({
        'citations_status': 'NOT_CONFIGURED - Citation management requires research database',
        'features': ['automated citation formatting', 'reference management']
    })

@research_bp.route('/notebook')
def get_notebook():
    """GET /research/notebook - Research notebook store"""
    return jsonify({
        'notebook_status': 'NOT_CONFIGURED - Notebook store requires database configuration',
        'features': ['research notes', 'methodology tracking', 'data storage']
    })

@research_bp.route('/institutes')
def list_institutes():
    """GET /research/institutes - List research institute connections"""
    return jsonify({
        'institutes': 'NOT_CONFIGURED - Institute connections require API configurations',
        'supported': ['Semantic Scholar', 'CrossRef', 'ArXiv', 'PubMed', 'IEEE']
    })

@research_bp.route('/adapters/status')
def adapter_status():
    """GET /research/adapters/status - Check research adapter status"""
    adapters = {
        'semantic_scholar': 'NOT_CONFIGURED' if not getattr(Config, 'SEMANTIC_SCHOLAR_API_KEY', None) else 'CONFIGURED',
        'crossref': 'NOT_CONFIGURED' if not getattr(Config, 'CROSSREF_API_KEY', None) else 'CONFIGURED',
        'arxiv': 'NOT_CONFIGURED' if not getattr(Config, 'ARXIV_API_KEY', None) else 'CONFIGURED',
        'pubmed': 'NOT_CONFIGURED' if not getattr(Config, 'PUBMED_API_KEY', None) else 'CONFIGURED'
    }
    
    return jsonify({
        'adapters': adapters,
        'configured_count': sum(1 for status in adapters.values() if status == 'CONFIGURED')
    })