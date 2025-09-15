"""
Cấu hình tối ưu hóa cho YouTube Telegram Bot
Configuration file for optimized YouTube Telegram Bot
"""

# OPTIMIZATION SETTINGS - Cài đặt tối ưu hóa
class BotOptimization:
    """Cấu hình tối ưu hóa tốc độ cho bot"""
    
    # Re-registration interval (seconds)
    # Khoảng thời gian đăng ký lại subscription
    # Mặc định: 3600s (1 giờ) thay vì 86400s (24 giờ)
    REREGISTER_INTERVAL = 3600  # 1 hour for faster updates
    
    # HTTP request timeout (seconds)
    # Timeout cho các HTTP request
    # Mặc định: 3.0s cho phản hồi nhanh
    HTTP_TIMEOUT = 3.0  # 3 seconds for faster response
    
    # Server startup timeout (seconds)
    # Timeout cho quá trình khởi động server
    STARTUP_TIMEOUT = 10.0  # 10 seconds for server startup
    
    # Ngrok connection timeout (seconds)
    # Timeout cho kết nối ngrok
    NGROK_TIMEOUT = 15.0  # 15 seconds for ngrok connection
    
    # Maximum retry attempts
    # Số lần thử lại tối đa
    MAX_RETRY_ATTEMPTS = 3
    
    # Retry delay (seconds)
    # Thời gian chờ giữa các lần thử lại
    RETRY_DELAY = 1.0


# TIMEZONE SETTINGS - Cài đặt múi giờ
class TimezoneConfig:
    """Cấu hình múi giờ"""
    
    # Vietnam timezone offset (hours from UTC)
    # Múi giờ Việt Nam (số giờ so với UTC)
    VN_TIMEZONE_OFFSET = 7  # UTC+7
    
    # Date format for display
    # Định dạng hiển thị ngày tháng
    DATE_FORMAT = "%d/%m/%Y %H:%M:%S"
    
    # Timezone label
    # Nhãn múi giờ
    TIMEZONE_LABEL = "Giờ VN"


# TELEGRAM SETTINGS - Cài đặt Telegram
class TelegramConfig:
    """Cấu hình Telegram bot"""
    
    # Message parsing mode
    # Chế độ parse tin nhắn
    PARSE_MODE = "MarkdownV2"
    
    # Disable web page preview
    # Tắt preview trang web
    DISABLE_WEB_PREVIEW = False
    
    # Fallback parse mode when MarkdownV2 fails
    # Chế độ parse dự phòng khi MarkdownV2 lỗi
    FALLBACK_PARSE_MODE = None  # Plain text
    
    # Connection timeout for Telegram API
    # Timeout kết nối Telegram API
    API_TIMEOUT = 5.0  # 5 seconds


# LOGGING SETTINGS - Cài đặt logging
class LoggingConfig:
    """Cấu hình logging"""
    
    # Log level
    # Mức độ log
    LOG_LEVEL = "INFO"
    
    # Log format
    # Định dạng log
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Enable debug logging for optimization tracking
    # Bật debug logging để theo dõi tối ưu hóa
    DEBUG_OPTIMIZATION = True


# PERFORMANCE SETTINGS - Cài đặt hiệu suất
class PerformanceConfig:
    """Cấu hình hiệu suất"""
    
    # Asyncio loop policy
    # Chính sách vòng lặp asyncio
    USE_UVLOOP = False  # Set to True if uvloop is available
    
    # Connection pool size
    # Kích thước pool kết nối
    CONNECTION_POOL_SIZE = 10
    
    # Keep-alive connections
    # Kết nối keep-alive
    KEEP_ALIVE_CONNECTIONS = 5
    
    # Request timeout for YouTube API
    # Timeout request cho YouTube API
    YOUTUBE_API_TIMEOUT = 5.0


# SECURITY SETTINGS - Cài đặt bảo mật
class SecurityConfig:
    """Cấu hình bảo mật"""
    
    # Use HTTPS for ngrok
    # Sử dụng HTTPS cho ngrok
    USE_HTTPS_NGROK = True
    
    # Webhook password length
    # Độ dài mật khẩu webhook
    WEBHOOK_PASSWORD_LENGTH = 32
    
    # Enable webhook signature verification
    # Bật xác thực chữ ký webhook
    VERIFY_WEBHOOK_SIGNATURE = True


def get_optimization_summary():
    """Trả về tóm tắt các tối ưu hóa được áp dụng"""
    return {
        "reregister_interval": f"{BotOptimization.REREGISTER_INTERVAL}s (instead of 24h)",
        "http_timeout": f"{BotOptimization.HTTP_TIMEOUT}s",
        "timezone": f"UTC+{TimezoneConfig.VN_TIMEZONE_OFFSET} (Vietnam)",
        "ngrok_https": SecurityConfig.USE_HTTPS_NGROK,
        "connection_pool": PerformanceConfig.CONNECTION_POOL_SIZE,
        "api_timeout": f"{TelegramConfig.API_TIMEOUT}s"
    }


def print_optimization_info():
    """In thông tin tối ưu hóa ra console"""
    print("🚀 YouTube Telegram Bot - Optimization Settings:")
    print("=" * 50)
    
    summary = get_optimization_summary()
    for key, value in summary.items():
        print(f"  📍 {key.replace('_', ' ').title()}: {value}")
    
    print("=" * 50)
    print("✅ All optimizations applied for faster YouTube notifications!")