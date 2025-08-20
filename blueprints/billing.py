from flask import Blueprint, jsonify, request
from config import Config

billing_bp = Blueprint('billing', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires payment provider configuration',
        'required_env_vars': ['STRIPE_SECRET_KEY', 'BILLING_DATABASE_URL']
    }), 400

@billing_bp.route('/checkout', methods=['POST'])
def create_checkout():
    """POST /billing/checkout - Create payment checkout session"""
    if not getattr(Config, 'STRIPE_SECRET_KEY', None):
        return not_configured_response('Payment Checkout')
    
    return jsonify({
        'checkout_status': 'NOT_CONFIGURED - Stripe payment service not configured',
        'features': ['subscription billing', 'one-time payments', 'usage-based pricing']
    })

@billing_bp.route('/portal', methods=['POST'])
def customer_portal():
    """POST /billing/portal - Access customer billing portal"""
    if not getattr(Config, 'STRIPE_SECRET_KEY', None):
        return not_configured_response('Customer Portal')
    
    return jsonify({
        'portal_status': 'NOT_CONFIGURED - Stripe customer portal not configured',
        'features': ['subscription management', 'payment methods', 'billing history']
    })

@billing_bp.route('/webhooks/<provider>', methods=['POST'])
def handle_webhook(provider):
    """POST /webhooks/{provider} - Handle payment provider webhooks"""
    if provider == 'stripe' and not getattr(Config, 'STRIPE_SECRET_KEY', None):
        return not_configured_response(f'{provider.title()} Webhooks')
    
    return jsonify({
        'webhook_status': f'NOT_CONFIGURED - {provider.title()} webhook handler not configured',
        'provider': provider,
        'supported_events': ['payment_succeeded', 'payment_failed', 'subscription_updated']
    })

@billing_bp.route('/usage/<module>')
def get_module_usage(module):
    """GET /billing/usage/{module} - Get usage metrics for billing"""
    if not getattr(Config, 'USAGE_TRACKING_URL', None):
        return not_configured_response('Usage Tracking')
    
    return jsonify({
        'module': module,
        'usage_status': 'NOT_CONFIGURED - Usage tracking service not configured',
        'metrics': ['api_calls', 'processing_time', 'storage_used', 'bandwidth']
    })

@billing_bp.route('/plans')
def get_plans():
    """GET /billing/plans - Get available billing plans"""
    return jsonify({
        'plans_status': 'NOT_CONFIGURED - Billing plans require Stripe configuration',
        'plan_types': ['per_module', 'usage_based', 'enterprise']
    })

@billing_bp.route('/subscription')
def get_subscription():
    """GET /billing/subscription - Get current subscription details"""
    if not getattr(Config, 'STRIPE_SECRET_KEY', None):
        return not_configured_response('Subscription Management')
    
    return jsonify({
        'subscription_status': 'NOT_CONFIGURED - Subscription service not configured'
    })