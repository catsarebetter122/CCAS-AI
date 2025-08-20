from flask import Blueprint, jsonify, request
from services.external_api import ExternalAPIService
from services.system_monitor import SystemMonitor
from config import Config

api_bp = Blueprint('api', __name__)

@api_bp.route('/health')
def health_check():
    """API health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'CryptoCypher Automation System'})

@api_bp.route('/config-status')
def config_status():
    """Check configuration status of external services"""
    missing_creds = Config.get_missing_credentials()
    configured_services = []
    
    if Config.AUTOMATION_API_KEY and Config.AUTOMATION_API_URL:
        configured_services.append('automation')
    if Config.MONITORING_API_KEY and Config.MONITORING_API_URL:
        configured_services.append('monitoring')
    if Config.SYSTEM_CONTROL_API_KEY and Config.SYSTEM_CONTROL_API_URL:
        configured_services.append('system_control')
    if Config.CLIENT_API_KEY and Config.CLIENT_API_URL:
        configured_services.append('client')
    
    return jsonify({
        'configured_services': configured_services,
        'missing_credentials': missing_creds,
        'ready_for_production': len(missing_creds) == 0
    })

@api_bp.route('/real-time-data')
def real_time_data():
    """Fetch real-time data from configured services"""
    try:
        monitor = SystemMonitor()
        api_service = ExternalAPIService()
        
        # Always provide system metrics (these work without external services)
        real_time_data = {
            'timestamp': monitor.get_current_timestamp(),
            'system_metrics': monitor.get_real_time_metrics(),
            'external_data': api_service.fetch_real_time_data(),
            'service_status': api_service.get_service_health()
        }
        
        return jsonify(real_time_data)
    except Exception as e:
        return jsonify({
            'error': 'Real-time data unavailable',
            'message': f'Unable to fetch real-time data: {str(e)}',
            'timestamp': None,
            'data': None
        }), 500

@api_bp.route('/campus-navigation')
def campus_navigation():
    """Get campus navigation structure - provides basic structure even without external services"""
    
    # Basic campus structure that works without external APIs
    basic_structure = {
        'sections': [
            {
                'id': 'admin-hub',
                'name': 'Administration Hub',
                'icon': 'cogs',
                'url': '/admin',
                'description': 'System administration and control center'
            },
            {
                'id': 'client-portal',
                'name': 'Client Portal',
                'icon': 'user-cog',
                'url': '/client',
                'description': 'Client data management and services'
            },
            {
                'id': 'monitoring-center',
                'name': 'Monitoring Center',
                'icon': 'chart-line',
                'url': '#monitoring',
                'description': 'Real-time system monitoring and analytics'
            },
            {
                'id': 'automation-lab',
                'name': 'Automation Laboratory',
                'icon': 'robot',
                'url': '#automation',
                'description': 'Automation workflow management'
            },
            {
                'id': 'security-vault',
                'name': 'Security Vault',
                'icon': 'shield-alt',
                'url': '#security',
                'description': 'Security configuration and access control'
            },
            {
                'id': 'data-nexus',
                'name': 'Data Nexus',
                'icon': 'database',
                'url': '#data',
                'description': 'Data storage and analytics center'
            }
        ]
    }
    
    if Config.AUTOMATION_API_KEY:
        try:
            # Try to get enhanced structure from external API
            api_service = ExternalAPIService()
            enhanced_structure = api_service.get_campus_structure()
            return jsonify(enhanced_structure)
        except Exception:
            # Fall back to basic structure if external API fails
            pass
    
    return jsonify(basic_structure)

@api_bp.route('/channels')
def channels():
    """Get channel tree structure - provides basic structure even without external services"""
    
    # Basic channel structure that works without external APIs
    basic_channels = {
        'groups': [
            {
                'id': 'system-channels',
                'name': 'System Channels',
                'channels': [
                    {'id': 'system-status', 'name': 'System Status', 'status': 'online'},
                    {'id': 'real-time-metrics', 'name': 'Real-time Metrics', 'status': 'online'},
                    {'id': 'error-logs', 'name': 'Error Logs', 'status': 'online'}
                ]
            },
            {
                'id': 'automation-channels',
                'name': 'Automation Channels',
                'channels': [
                    {'id': 'workflow-engine', 'name': 'Workflow Engine', 'status': 'offline' if not Config.AUTOMATION_API_KEY else 'online'},
                    {'id': 'task-scheduler', 'name': 'Task Scheduler', 'status': 'offline' if not Config.AUTOMATION_API_KEY else 'online'},
                    {'id': 'process-monitor', 'name': 'Process Monitor', 'status': 'offline' if not Config.AUTOMATION_API_KEY else 'online'}
                ]
            },
            {
                'id': 'client-channels',
                'name': 'Client Channels',
                'channels': [
                    {'id': 'client-data', 'name': 'Client Data Stream', 'status': 'offline' if not Config.CLIENT_API_KEY else 'online'},
                    {'id': 'client-sessions', 'name': 'Active Sessions', 'status': 'offline' if not Config.CLIENT_API_KEY else 'online'},
                    {'id': 'client-requests', 'name': 'Request Queue', 'status': 'offline' if not Config.CLIENT_API_KEY else 'online'}
                ]
            },
            {
                'id': 'monitoring-channels',
                'name': 'Monitoring Channels',
                'channels': [
                    {'id': 'health-check', 'name': 'Health Monitoring', 'status': 'offline' if not Config.MONITORING_API_KEY else 'online'},
                    {'id': 'performance', 'name': 'Performance Metrics', 'status': 'offline' if not Config.MONITORING_API_KEY else 'online'},
                    {'id': 'alerts', 'name': 'Alert System', 'status': 'offline' if not Config.MONITORING_API_KEY else 'online'}
                ]
            }
        ]
    }
    
    if Config.AUTOMATION_API_KEY:
        try:
            # Try to get enhanced channel structure from external API
            api_service = ExternalAPIService()
            channel_data = api_service.get_automation_controls()
            if isinstance(channel_data, dict) and 'channels' in channel_data:
                return jsonify({'groups': channel_data['channels']})
        except Exception:
            # Fall back to basic structure if external API fails
            pass
    
    return jsonify(basic_channels)

@api_bp.route('/section-content/<section_id>')
def section_content(section_id):
    """Get content for a specific section"""
    
    # Create section-specific content based on section ID
    section_content_map = {
        'admin-hub': {
            'widgets': [
                {
                    'title': 'Administration Overview',
                    'content': 'Central command center for all system operations. Monitor system health, manage configurations, and execute administrative tasks.'
                },
                {
                    'title': 'Quick Actions',
                    'content': 'System restart, configuration backup, user management, and security audit tools available here.'
                }
            ]
        },
        'client-portal': {
            'widgets': [
                {
                    'title': 'Client Management',
                    'content': 'Manage client accounts, view service usage, and handle client-specific configurations and data.'
                },
                {
                    'title': 'Service Integration',
                    'content': 'Connect and manage external client services, APIs, and data synchronization processes.'
                }
            ]
        },
        'monitoring-center': {
            'widgets': [
                {
                    'title': 'System Monitoring',
                    'content': 'Real-time system performance metrics, resource usage, and health status monitoring.'
                },
                {
                    'title': 'Alert Management',
                    'content': 'Configure system alerts, thresholds, and notification settings for proactive monitoring.'
                }
            ]
        },
        'automation-lab': {
            'widgets': [
                {
                    'title': 'YouTube Module (16+ Channels)',
                    'content': 'Multi-channel YouTube automation: analytics, content generation, script writing, voice synthesis, video rendering, thumbnail creation, and automated uploads.',
                    'link': '/modules/youtube'
                },
                {
                    'title': 'E-Commerce Module',
                    'content': 'Dropshipping and brand management: multi-platform listings (Shopify, WooCommerce, Etsy, Amazon, eBay), automated fulfillment, pricing optimization, and analytics.',
                    'link': '/modules/ecommerce'
                },
                {
                    'title': 'AI Agency Builder',
                    'content': 'App/website/software generation: automated scaffolding, spec processing, deployment adapters (Vercel, Replit, Docker), and usage-based billing.',
                    'link': '/modules/agency'
                },
                {
                    'title': 'Research Institute',
                    'content': 'Deep literature research: academic database integration (Semantic Scholar, CrossRef, ArXiv), automated report generation, citation management, and structured exports.',
                    'link': '/modules/research'
                },
                {
                    'title': 'Copywriting Engine',
                    'content': 'Content generation: landing pages, email marketing, ad copy, SEO briefs with tone/brand controls and automated review workflows.',
                    'link': '/modules/copywriting'
                },
                {
                    'title': 'Automation Blueprints',
                    'content': 'Custom workflow automation: blueprint creation, Celery DAG execution, connector management, and real-time job tracking with WebSocket logs.',
                    'link': '/modules/automation'
                }
            ]
        },
        'security-vault': {
            'widgets': [
                {
                    'title': 'Access Control',
                    'content': 'Manage user permissions, authentication settings, and security policies.'
                },
                {
                    'title': 'Security Configuration',
                    'content': 'Configure API keys, encryption settings, and security monitoring protocols.'
                }
            ]
        },
        'data-nexus': {
            'widgets': [
                {
                    'title': 'Data Analytics',
                    'content': 'View data trends, generate reports, and analyze system usage patterns.'
                },
                {
                    'title': 'Data Storage',
                    'content': 'Manage data retention policies, backup schedules, and storage optimization.'
                }
            ]
        }
    }
    
    # Get content for the requested section
    if section_id in section_content_map:
        content = section_content_map[section_id].copy()
    else:
        content = {
            'widgets': [
                {
                    'title': f'Section: {section_id}',
                    'content': f'Welcome to the {section_id} section. Content is being loaded...'
                }
            ]
        }
    
    # Add section ID to the response
    content['section_id'] = section_id
    
    # Try to enhance with external data if available
    if Config.AUTOMATION_API_KEY:
        try:
            api_service = ExternalAPIService()
            external_content = api_service.get_automation_controls()
            if isinstance(external_content, dict):
                # Add external data as additional content
                if 'external_data' not in content:
                    content['external_data'] = external_content
        except Exception:
            # Ignore external API errors and use basic content
            pass
    
    return jsonify(content)

@api_bp.route('/channel-data/<channel_id>')
def channel_data(channel_id):
    """Get data for a specific channel"""
    if not Config.AUTOMATION_API_KEY:
        return jsonify({
            'error': 'Channel data not configured',
            'message': 'Please configure external services to access channel data',
            'name': channel_id,
            'data': None
        }), 200
    
    try:
        api_service = ExternalAPIService()
        # Try to fetch channel-specific data
        data = api_service.get_automation_controls()
        return jsonify({
            'name': channel_id,
            'data': data if isinstance(data, dict) else None,
            'timestamp': SystemMonitor().get_current_timestamp()
        })
    except Exception as e:
        return jsonify({
            'error': 'Channel data unavailable',
            'message': f'Unable to fetch data for {channel_id}: {str(e)}',
            'name': channel_id,
            'data': None
        }), 200
