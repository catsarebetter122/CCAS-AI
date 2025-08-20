from flask import Blueprint, jsonify
from services.system_monitor import SystemMonitor
from config import Config
import time

status_bp = Blueprint('status', __name__)

@status_bp.route('/health')
def health_check():
    """GET /status/health - System health check"""
    try:
        monitor = SystemMonitor()
        system_status = monitor.get_system_status()
        
        # Check critical services
        critical_services = {
            'database': 'HEALTHY' if getattr(Config, 'DATABASE_URL', None) else 'NOT_CONFIGURED',
            'authentication': 'HEALTHY' if getattr(Config, 'JWT_SECRET_KEY', None) else 'NOT_CONFIGURED',
            'automation': 'HEALTHY' if getattr(Config, 'CELERY_BROKER_URL', None) else 'NOT_CONFIGURED'
        }
        
        overall_status = 'HEALTHY' if system_status and all(
            status == 'HEALTHY' for status in critical_services.values()
        ) else 'DEGRADED'
        
        return jsonify({
            'status': overall_status,
            'timestamp': monitor.get_current_timestamp(),
            'system': {
                'cpu_usage': system_status.get('cpu', {}).get('usage_percent', 0),
                'memory_usage': system_status.get('memory', {}).get('percent_used', 0),
                'disk_usage': system_status.get('disk', {}).get('percent_used', 0)
            },
            'services': critical_services,
            'uptime': system_status.get('processes', {}).get('current_pid', 'unknown')
        })
        
    except Exception as e:
        return jsonify({
            'status': 'UNHEALTHY',
            'timestamp': time.time(),
            'error': str(e)
        }), 500

@status_bp.route('/metrics')
def get_metrics():
    """GET /status/metrics - System metrics"""
    try:
        monitor = SystemMonitor()
        system_metrics = monitor.get_real_time_metrics()
        system_status = monitor.get_system_status()
        
        # Service configuration status
        service_metrics = {
            'youtube_module': 1 if getattr(Config, 'YOUTUBE_API_KEY', None) else 0,
            'ecommerce_module': 1 if getattr(Config, 'SHOPIFY_API_KEY', None) else 0,
            'agency_module': 1 if getattr(Config, 'CODE_GENERATION_API_KEY', None) else 0,
            'research_module': 1 if getattr(Config, 'SEMANTIC_SCHOLAR_API_KEY', None) else 0,
            'copywriting_module': 1 if getattr(Config, 'COPYWRITING_AI_API_KEY', None) else 0,
            'automation_module': 1 if getattr(Config, 'CELERY_BROKER_URL', None) else 0
        }
        
        return jsonify({
            'timestamp': monitor.get_current_timestamp(),
            'system_metrics': {
                'cpu_usage_percent': system_status.get('cpu', {}).get('usage_percent', 0),
                'memory_usage_percent': system_status.get('memory', {}).get('percent_used', 0),
                'disk_usage_percent': system_status.get('disk', {}).get('percent_used', 0),
                'active_processes': system_status.get('processes', {}).get('total_count', 0),
                'uptime_seconds': system_metrics.get('uptime', 0)
            },
            'service_metrics': service_metrics,
            'configuration_health': {
                'total_modules': 6,
                'configured_modules': sum(service_metrics.values()),
                'configuration_percentage': (sum(service_metrics.values()) / 6) * 100
            },
            'load_average': system_metrics.get('load_average', {})
        })
        
    except Exception as e:
        return jsonify({
            'error': 'Metrics collection failed',
            'message': str(e),
            'timestamp': time.time()
        }), 500

@status_bp.route('/modules')
def module_status():
    """GET /status/modules - Automation module status"""
    modules = {
        'youtube': {
            'status': 'CONFIGURED' if getattr(Config, 'YOUTUBE_API_KEY', None) else 'NOT_CONFIGURED',
            'features': ['Analytics', 'Content Generation', 'Video Processing', 'Upload'],
            'endpoints': 16
        },
        'ecommerce': {
            'status': 'CONFIGURED' if getattr(Config, 'SHOPIFY_API_KEY', None) else 'NOT_CONFIGURED',
            'features': ['Dropshipping', 'Brand Management', 'Multi-Platform', 'Analytics'],
            'endpoints': 8
        },
        'agency': {
            'status': 'CONFIGURED' if getattr(Config, 'CODE_GENERATION_API_KEY', None) else 'NOT_CONFIGURED',
            'features': ['App Generation', 'Website Building', 'Software Scaffolding', 'Deployment'],
            'endpoints': 7
        },
        'research': {
            'status': 'CONFIGURED' if getattr(Config, 'SEMANTIC_SCHOLAR_API_KEY', None) else 'NOT_CONFIGURED',
            'features': ['Literature Search', 'Report Generation', 'Citation Management', 'Institute Access'],
            'endpoints': 6
        },
        'copywriting': {
            'status': 'CONFIGURED' if getattr(Config, 'COPYWRITING_AI_API_KEY', None) else 'NOT_CONFIGURED',
            'features': ['Landing Pages', 'Email Marketing', 'Ad Copy', 'SEO Briefs'],
            'endpoints': 7
        },
        'automation': {
            'status': 'CONFIGURED' if getattr(Config, 'CELERY_BROKER_URL', None) else 'NOT_CONFIGURED',
            'features': ['Blueprint Management', 'Workflow Execution', 'DAG Processing', 'Job Tracking'],
            'endpoints': 7
        }
    }
    
    return jsonify({
        'modules': modules,
        'summary': {
            'total_modules': len(modules),
            'configured_modules': sum(1 for module in modules.values() if module['status'] == 'CONFIGURED'),
            'total_endpoints': sum(module['endpoints'] for module in modules.values())
        }
    })