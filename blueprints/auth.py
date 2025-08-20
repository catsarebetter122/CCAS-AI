from flask import Blueprint, jsonify, request
from config import Config

auth_bp = Blueprint('auth', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires authentication service configuration',
        'required_env_vars': ['JWT_SECRET_KEY', 'AUTH_DATABASE_URL']
    }), 400

@auth_bp.route('/register', methods=['POST'])
def register():
    """POST /auth/register - User registration"""
    if not getattr(Config, 'JWT_SECRET_KEY', None):
        return not_configured_response('User Registration')
    
    return jsonify({
        'registration_status': 'NOT_CONFIGURED - Authentication service not configured'
    })

@auth_bp.route('/login', methods=['POST'])
def login():
    """POST /auth/login - User login"""
    if not getattr(Config, 'JWT_SECRET_KEY', None):
        return not_configured_response('User Login')
    
    return jsonify({
        'login_status': 'NOT_CONFIGURED - Authentication service not configured'
    })

@auth_bp.route('/refresh', methods=['POST'])
def refresh():
    """POST /auth/refresh - Refresh authentication token"""
    if not getattr(Config, 'JWT_SECRET_KEY', None):
        return not_configured_response('Token Refresh')
    
    return jsonify({
        'refresh_status': 'NOT_CONFIGURED - Token service not configured'
    })

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """POST /auth/logout - User logout"""
    if not getattr(Config, 'JWT_SECRET_KEY', None):
        return not_configured_response('User Logout')
    
    return jsonify({
        'logout_status': 'NOT_CONFIGURED - Authentication service not configured'
    })

@auth_bp.route('/me')
def get_user():
    """GET /me - Get current user profile"""
    if not getattr(Config, 'JWT_SECRET_KEY', None):
        return not_configured_response('User Profile')
    
    return jsonify({
        'user_status': 'NOT_CONFIGURED - User service not configured'
    })

@auth_bp.route('/orgs')
def get_orgs():
    """GET /orgs - Get user organizations"""
    if not getattr(Config, 'ORG_DATABASE_URL', None):
        return not_configured_response('Organization Management')
    
    return jsonify({
        'orgs_status': 'NOT_CONFIGURED - Organization service not configured'
    })

@auth_bp.route('/orgs', methods=['POST'])
def create_org():
    """POST /orgs - Create new organization"""
    if not getattr(Config, 'ORG_DATABASE_URL', None):
        return not_configured_response('Organization Creation')
    
    return jsonify({
        'creation_status': 'NOT_CONFIGURED - Organization service not configured'
    })

@auth_bp.route('/orgs/<org_id>/invite', methods=['POST'])
def invite_to_org(org_id):
    """POST /orgs/{id}/invite - Invite user to organization"""
    if not getattr(Config, 'INVITATION_SERVICE_URL', None):
        return not_configured_response('Organization Invitations')
    
    return jsonify({
        'org_id': org_id,
        'invite_status': 'NOT_CONFIGURED - Invitation service not configured'
    })

@auth_bp.route('/orgs/<org_id>/revoke', methods=['POST'])
def revoke_from_org(org_id):
    """POST /orgs/{id}/revoke - Revoke user from organization"""
    if not getattr(Config, 'ORG_DATABASE_URL', None):
        return not_configured_response('Organization Access Revocation')
    
    return jsonify({
        'org_id': org_id,
        'revoke_status': 'NOT_CONFIGURED - Organization service not configured'
    })