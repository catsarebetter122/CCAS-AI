import os
import logging
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

def create_app():
    app = Flask(__name__)
    
    # Configure app
    app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-change-in-production")
    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)
    
    # Enable CORS for API endpoints
    CORS(app)
    
    # Register blueprints
    from blueprints.admin import admin_bp
    from blueprints.client import client_bp
    from blueprints.api import api_bp
    from blueprints.youtube import youtube_bp
    from blueprints.ecommerce import ecommerce_bp
    from blueprints.agency import agency_bp
    from blueprints.research import research_bp
    from blueprints.copywriting import copywriting_bp
    from blueprints.automation import automation_bp
    from blueprints.auth import auth_bp
    from blueprints.status import status_bp
    from blueprints.billing import billing_bp
    
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(client_bp, url_prefix='/client')
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(youtube_bp, url_prefix='/yt')
    app.register_blueprint(ecommerce_bp, url_prefix='/eco')
    app.register_blueprint(agency_bp, url_prefix='/agency')
    app.register_blueprint(research_bp, url_prefix='/research')
    app.register_blueprint(copywriting_bp, url_prefix='/copy')
    app.register_blueprint(automation_bp, url_prefix='/other')
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(status_bp, url_prefix='/status')
    app.register_blueprint(billing_bp, url_prefix='/billing')
    
    # WebSocket logs endpoint (placeholder - requires WebSocket library)
    @app.route('/ws/logs')
    def websocket_logs():
        project_id = request.args.get('projectId', 'unknown')
        return jsonify({
            'error': 'NOT_CONFIGURED',
            'message': 'WebSocket logs streaming requires WebSocket server configuration',
            'project_id': project_id,
            'required_setup': 'Flask-SocketIO or similar WebSocket library'
        }), 400
    
    # Module routes
    @app.route('/modules/youtube')
    def youtube_module():
        return render_template('modules/youtube.html')
    
    @app.route('/modules/ecommerce')
    def ecommerce_module():
        return render_template('modules/ecommerce.html')
    
    @app.route('/modules/agency')
    def agency_module():
        return render_template('modules/agency.html')
    
    @app.route('/modules/research')
    def research_module():
        return render_template('modules/research.html')
    
    @app.route('/modules/copywriting')
    def copywriting_module():
        return render_template('modules/copywriting.html')
    
    @app.route('/modules/automation')
    def automation_module():
        return render_template('modules/automation.html')
    
    # Root route
    @app.route('/')
    def index():
        return '''
        <h1>CryptoCypher Automation System (CCAS)</h1>
        <p>Welcome to the 64th-century automation platform</p>
        <ul>
            <li><a href="/admin">Admin Portal</a></li>
            <li><a href="/client">Client Portal</a></li>
        </ul>
        '''
    
    return app

app = create_app()
