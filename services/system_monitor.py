import psutil
import time
import logging
from datetime import datetime

class SystemMonitor:
    """Real system monitoring - NO simulated data"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def get_current_timestamp(self):
        """Get current timestamp"""
        return datetime.utcnow().isoformat() + 'Z'
    
    def get_system_status(self):
        """Get real system status metrics"""
        try:
            # Get real system metrics using psutil
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            # Get network stats
            network = psutil.net_io_counters()
            
            # Get process count
            process_count = len(psutil.pids())
            
            return {
                'timestamp': self.get_current_timestamp(),
                'cpu': {
                    'usage_percent': cpu_percent,
                    'core_count': psutil.cpu_count()
                },
                'memory': {
                    'total_gb': round(memory.total / (1024**3), 2),
                    'used_gb': round(memory.used / (1024**3), 2),
                    'available_gb': round(memory.available / (1024**3), 2),
                    'percent_used': memory.percent
                },
                'disk': {
                    'total_gb': round(disk.total / (1024**3), 2),
                    'used_gb': round(disk.used / (1024**3), 2),
                    'free_gb': round(disk.free / (1024**3), 2),
                    'percent_used': round((disk.used / disk.total) * 100, 1)
                },
                'network': {
                    'bytes_sent': network.bytes_sent,
                    'bytes_received': network.bytes_recv,
                    'packets_sent': network.packets_sent,
                    'packets_received': network.packets_recv
                },
                'processes': {
                    'total_count': process_count,
                    'current_pid': psutil.Process().pid
                }
            }
        except Exception as e:
            self.logger.error(f"Failed to get system status: {str(e)}")
            raise
    
    def get_real_time_metrics(self):
        """Get real-time system metrics"""
        try:
            # Real-time CPU and memory sampling
            cpu_times = psutil.cpu_times()
            load_avg = psutil.getloadavg() if hasattr(psutil, 'getloadavg') else [0, 0, 0]
            
            return {
                'timestamp': self.get_current_timestamp(),
                'cpu_times': {
                    'user': cpu_times.user,
                    'system': cpu_times.system,
                    'idle': cpu_times.idle
                },
                'load_average': {
                    '1min': load_avg[0],
                    '5min': load_avg[1],
                    '15min': load_avg[2]
                },
                'uptime': time.time() - psutil.boot_time()
            }
        except Exception as e:
            self.logger.error(f"Failed to get real-time metrics: {str(e)}")
            raise
