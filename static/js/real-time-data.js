// Real-time data fetching and management
class RealTimeDataManager {
    constructor() {
        this.updateInterval = 5000; // 5 seconds
        this.intervalId = null;
        this.isActive = false;
        this.errorCount = 0;
        this.maxErrors = 3;
    }

    start() {
        if (this.isActive) return;
        
        console.log('Starting real-time data updates...');
        this.isActive = true;
        this.errorCount = 0;
        
        // Initial fetch
        this.fetchData();
        
        // Set up periodic updates
        this.intervalId = setInterval(() => {
            this.fetchData();
        }, this.updateInterval);
    }

    stop() {
        if (!this.isActive) return;
        
        console.log('Stopping real-time data updates...');
        this.isActive = false;
        
        if (this.intervalId) {
            clearInterval(this.intervalId);
            this.intervalId = null;
        }
    }

    async fetchData() {
        try {
            const response = await fetch('/api/real-time-data');
            const data = await response.json();
            
            if (data.error && data.timestamp === null) {
                // Complete failure - no data available
                throw new Error(data.message || 'Real-time data fetch failed');
            }
            
            // Handle partial data (system metrics may be available even if external services aren't)
            this.handleDataUpdate(data);
            this.errorCount = 0; // Reset error count on success
            
        } catch (error) {
            console.error('Real-time data fetch error:', error);
            this.handleDataError(error);
            this.errorCount++;
            
            // Stop updates if too many errors
            if (this.errorCount >= this.maxErrors) {
                this.stop();
                this.showCriticalError('Too many consecutive errors. Real-time updates stopped.');
            }
        }
    }

    handleDataUpdate(data) {
        // Update system metrics (should always be available)
        if (data.system_metrics) {
            this.updateSystemMetrics(data.system_metrics);
        }
        
        // Update external data displays (may not be available)
        if (data.external_data) {
            this.updateExternalData(data.external_data);
        }
        
        // Update service status indicators (may not be available)
        if (data.service_status) {
            this.updateServiceStatus(data.service_status);
        }
        
        // Update timestamp
        this.updateLastUpdateTime(data.timestamp);
        
        // Clear any previous errors if we got data
        if (data.timestamp) {
            const errorContainer = document.getElementById('realtime-errors');
            if (errorContainer) {
                errorContainer.innerHTML = '';
            }
        }
        
        // Trigger custom event for other components
        window.dispatchEvent(new CustomEvent('realTimeDataUpdate', { detail: data }));
    }

    updateSystemMetrics(metrics) {
        if (!metrics) return;

        // Update CPU usage
        const cpuElement = document.getElementById('cpu-usage');
        if (cpuElement && metrics.cpu_times) {
            const cpuUsage = this.calculateCpuUsage(metrics.cpu_times);
            cpuElement.textContent = `${cpuUsage.toFixed(1)}%`;
            
            // Apply color based on usage
            cpuElement.className = cpuUsage > 80 ? 'matrix-text text-danger' : 'matrix-text';
        }

        // Update load average
        const loadElement = document.getElementById('load-average');
        if (loadElement && metrics.load_average) {
            loadElement.textContent = `${metrics.load_average['1min'].toFixed(2)}`;
        }

        // Update uptime
        const uptimeElement = document.getElementById('uptime');
        if (uptimeElement && metrics.uptime) {
            const uptimeFormatted = this.formatUptime(metrics.uptime);
            uptimeElement.textContent = uptimeFormatted;
        }
    }

    updateExternalData(externalData) {
        if (!externalData) {
            // Show not configured message for automation data
            const automationElement = document.getElementById('automation-data');
            if (automationElement) {
                automationElement.innerHTML = `
                    <div class="matrix-alert matrix-alert-warning">
                        <i class="fas fa-cog"></i> External automation data will appear here when services are configured.
                    </div>
                `;
            }
            return;
        }

        // Update automation data
        if (externalData.automation) {
            const automationElement = document.getElementById('automation-data');
            if (automationElement) {
                if (externalData.automation.error) {
                    automationElement.innerHTML = `
                        <div class="matrix-alert matrix-alert-warning">
                            <i class="fas fa-exclamation-triangle"></i> ${externalData.automation.error}
                        </div>
                    `;
                } else {
                    automationElement.innerHTML = `
                        <div class="matrix-terminal">
                            ${JSON.stringify(externalData.automation, null, 2)}
                        </div>
                    `;
                }
            }
        }

        // Update client data
        if (externalData.client) {
            const clientElement = document.getElementById('client-data');
            if (clientElement) {
                if (externalData.client.error) {
                    clientElement.innerHTML = `
                        <div class="matrix-alert matrix-alert-warning">
                            <i class="fas fa-exclamation-triangle"></i> ${externalData.client.error}
                        </div>
                    `;
                } else {
                    clientElement.innerHTML = `
                        <div class="matrix-terminal">
                            ${JSON.stringify(externalData.client, null, 2)}
                        </div>
                    `;
                }
            }
        }
    }

    updateServiceStatus(serviceStatus) {
        if (!serviceStatus) {
            // Set all services to not configured
            const services = ['automation', 'monitoring', 'system_control', 'client'];
            services.forEach(serviceName => {
                const statusElement = document.getElementById(`${serviceName}-status`);
                if (statusElement) {
                    statusElement.className = 'matrix-status matrix-status-offline';
                    statusElement.title = `${serviceName} service not configured`;
                }
            });
            return;
        }

        Object.keys(serviceStatus).forEach(serviceName => {
            const statusElement = document.getElementById(`${serviceName}-status`);
            if (statusElement) {
                const status = serviceStatus[serviceName];
                let statusClass = 'offline';
                if (status.status === 'healthy') statusClass = 'online';
                else if (status.status === 'not_configured') statusClass = 'offline';
                else if (status.status === 'unreachable') statusClass = 'error';
                
                statusElement.className = `matrix-status matrix-status-${statusClass}`;
                statusElement.title = status.error || `${serviceName} is ${status.status}`;
            }
        });
    }

    updateLastUpdateTime(timestamp) {
        const timeElement = document.getElementById('last-update');
        if (timeElement && timestamp) {
            const updateTime = new Date(timestamp).toLocaleTimeString();
            timeElement.textContent = `Last Update: ${updateTime}`;
        }
    }

    handleDataError(error) {
        // Show error in UI
        const errorContainer = document.getElementById('realtime-errors');
        if (errorContainer) {
            errorContainer.innerHTML = `
                <div class="matrix-alert matrix-alert-error">
                    <strong>Real-time Data Error:</strong> ${error.message}
                </div>
            `;
            
            // Apply glitch effect
            applyMatrixGlitch(errorContainer);
        }
    }

    showCriticalError(message) {
        const errorContainer = document.getElementById('realtime-errors');
        if (errorContainer) {
            errorContainer.innerHTML = `
                <div class="matrix-alert matrix-alert-error matrix-glitch">
                    <strong>CRITICAL ERROR:</strong> ${message}
                    <br><br>
                    <button class="matrix-btn" onclick="window.realTimeManager.start()">
                        Retry Connection
                    </button>
                </div>
            `;
        }
    }

    calculateCpuUsage(cpuTimes) {
        // Simple CPU usage calculation
        const total = cpuTimes.user + cpuTimes.system + cpuTimes.idle;
        const usage = ((cpuTimes.user + cpuTimes.system) / total) * 100;
        return Math.max(0, Math.min(100, usage));
    }

    formatUptime(uptimeSeconds) {
        const days = Math.floor(uptimeSeconds / 86400);
        const hours = Math.floor((uptimeSeconds % 86400) / 3600);
        const minutes = Math.floor((uptimeSeconds % 3600) / 60);
        
        return `${days}d ${hours}h ${minutes}m`;
    }
}

// Configuration status checker
class ConfigStatusChecker {
    constructor() {
        this.checkInterval = 30000; // 30 seconds
        this.intervalId = null;
    }

    async checkStatus() {
        try {
            const response = await fetch('/api/config-status');
            const status = await response.json();
            
            this.updateConfigStatus(status);
            
        } catch (error) {
            console.error('Config status check failed:', error);
            this.showConfigError(error.message);
        }
    }

    updateConfigStatus(status) {
        const statusContainer = document.getElementById('config-status');
        if (!statusContainer) return;

        const configuredCount = status.configured_services.length;
        const totalServices = configuredCount + status.missing_credentials.length;
        
        statusContainer.innerHTML = `
            <div class="matrix-card">
                <div class="matrix-card-header">System Configuration Status</div>
                <div class="widget-content">
                    <p><strong>Services Configured:</strong> ${configuredCount}/${totalServices}</p>
                    <p><strong>Production Ready:</strong> ${status.ready_for_production ? 'YES' : 'NO'}</p>
                    
                    ${status.configured_services.length > 0 ? `
                        <p><strong>Active Services:</strong></p>
                        <ul>
                            ${status.configured_services.map(service => `
                                <li><span class="matrix-status matrix-status-online"></span> ${service}</li>
                            `).join('')}
                        </ul>
                    ` : ''}
                    
                    ${status.missing_credentials.length > 0 ? `
                        <div class="matrix-alert matrix-alert-warning">
                            <strong>Missing Configuration:</strong>
                            <ul>
                                ${status.missing_credentials.map(cred => `<li>${cred}</li>`).join('')}
                            </ul>
                        </div>
                    ` : ''}
                </div>
            </div>
        `;
    }

    showConfigError(message) {
        const statusContainer = document.getElementById('config-status');
        if (statusContainer) {
            statusContainer.innerHTML = `
                <div class="matrix-alert matrix-alert-error">
                    <strong>Configuration Check Failed:</strong> ${message}
                </div>
            `;
        }
    }

    startChecking() {
        // Initial check
        this.checkStatus();
        
        // Periodic checks
        this.intervalId = setInterval(() => {
            this.checkStatus();
        }, this.checkInterval);
    }

    stopChecking() {
        if (this.intervalId) {
            clearInterval(this.intervalId);
            this.intervalId = null;
        }
    }
}

// Initialize real-time data management
document.addEventListener('DOMContentLoaded', function() {
    window.realTimeManager = new RealTimeDataManager();
    window.configStatusChecker = new ConfigStatusChecker();
    
    // Start real-time updates
    window.realTimeManager.start();
    window.configStatusChecker.startChecking();
    
    // Handle page visibility changes
    document.addEventListener('visibilitychange', function() {
        if (document.hidden) {
            window.realTimeManager.stop();
            window.configStatusChecker.stopChecking();
        } else {
            window.realTimeManager.start();
            window.configStatusChecker.startChecking();
        }
    });
});

// Cleanup on page unload
window.addEventListener('beforeunload', function() {
    if (window.realTimeManager) {
        window.realTimeManager.stop();
    }
    if (window.configStatusChecker) {
        window.configStatusChecker.stopChecking();
    }
});
