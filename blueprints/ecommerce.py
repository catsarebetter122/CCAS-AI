from flask import Blueprint, jsonify, request
from config import Config

ecommerce_bp = Blueprint('ecommerce', __name__)

def not_configured_response(feature):
    return jsonify({
        'error': 'NOT_CONFIGURED',
        'message': f'{feature} requires e-commerce platform configuration',
        'required_env_vars': ['SHOPIFY_API_KEY', 'WOO_API_KEY', 'ETSY_API_KEY', 'AMAZON_API_KEY', 'EBAY_API_KEY']
    }), 400

@ecommerce_bp.route('/listing', methods=['POST'])
def create_listing():
    """POST /eco/listing - Create product listings"""
    platforms_configured = []
    if getattr(Config, 'SHOPIFY_API_KEY', None): platforms_configured.append('Shopify')
    if getattr(Config, 'WOO_API_KEY', None): platforms_configured.append('WooCommerce')
    if getattr(Config, 'ETSY_API_KEY', None): platforms_configured.append('Etsy')
    if getattr(Config, 'AMAZON_API_KEY', None): platforms_configured.append('Amazon')
    if getattr(Config, 'EBAY_API_KEY', None): platforms_configured.append('eBay')
    
    if not platforms_configured:
        return not_configured_response('Product Listing Creation')
    
    return jsonify({
        'configured_platforms': platforms_configured,
        'listing_status': 'Would create listings when platforms are configured'
    })

@ecommerce_bp.route('/fulfill', methods=['POST'])
def fulfill_order():
    """POST /eco/fulfill - Handle order fulfillment"""
    if not getattr(Config, 'FULFILLMENT_API_KEY', None):
        return not_configured_response('Order Fulfillment')
    
    return jsonify({
        'fulfillment_status': 'NOT_CONFIGURED - Fulfillment service not configured',
        'modes': ['Dropshipping', 'Brand (organic)']
    })

@ecommerce_bp.route('/price/auto', methods=['POST'])
def auto_price():
    """POST /eco/price/auto - Automatic pricing optimization"""
    if not getattr(Config, 'PRICING_API_KEY', None):
        return not_configured_response('Automatic Pricing')
    
    return jsonify({
        'pricing_status': 'NOT_CONFIGURED - Pricing optimization not configured'
    })

@ecommerce_bp.route('/analytics')
def get_analytics():
    """GET /eco/analytics - E-commerce analytics"""
    if not getattr(Config, 'ANALYTICS_API_KEY', None):
        return not_configured_response('E-commerce Analytics')
    
    return jsonify({
        'analytics': 'E-commerce analytics would be provided here when configured'
    })

@ecommerce_bp.route('/catalog')
def get_catalog():
    """GET /eco/catalog - Product catalog management"""
    return jsonify({
        'catalog': 'NOT_CONFIGURED - Product catalog requires platform configuration',
        'features': ['products', 'variants', 'inventory', 'pricing', 'media']
    })

@ecommerce_bp.route('/platforms/status')
def platform_status():
    """GET /eco/platforms/status - Check platform connection status"""
    platforms = {
        'shopify': 'NOT_CONFIGURED' if not getattr(Config, 'SHOPIFY_API_KEY', None) else 'CONFIGURED',
        'woocommerce': 'NOT_CONFIGURED' if not getattr(Config, 'WOO_API_KEY', None) else 'CONFIGURED',
        'etsy': 'NOT_CONFIGURED' if not getattr(Config, 'ETSY_API_KEY', None) else 'CONFIGURED',
        'amazon': 'NOT_CONFIGURED' if not getattr(Config, 'AMAZON_API_KEY', None) else 'CONFIGURED',
        'ebay': 'NOT_CONFIGURED' if not getattr(Config, 'EBAY_API_KEY', None) else 'CONFIGURED'
    }
    
    return jsonify({
        'platforms': platforms,
        'configured_count': sum(1 for status in platforms.values() if status == 'CONFIGURED')
    })