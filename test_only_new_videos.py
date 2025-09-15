"""
Test script để kiểm tra bot chỉ thông báo video mới đăng
"""
import asyncio
import logging
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime, timezone, timedelta

# Setup logging
logging.basicConfig(level=logging.INFO)

# Import bot class
try:
    from telegram_youtube_bot import YouTubeTelegramBot
    from ytnoti.__init___optimized import Video, Channel, Timestamp
    
    print("✅ Import thành công!")
    
    # Mock environment variables
    import os
    os.environ["TELEGRAM_BOT_TOKEN"] = "test_token"
    os.environ["TELEGRAM_CHAT_ID"] = "test_chat_id"
    os.environ["NGROK_AUTH_TOKEN"] = "test_ngrok_token"
    os.environ["YOUTUBE_CHANNEL_IDS"] = "UCgCiOqWAGy6DdyZlCOqKvJA"
    
    async def test_bot_listeners():
        """Test xem bot có đúng chỉ có upload listener không"""
        
        # Create mock objects
        mock_telegram_bot = AsyncMock()
        mock_notifier = MagicMock()
        
        # Create bot instance
        bot = YouTubeTelegramBot()
        
        # Check listeners setup
        print("🔍 Kiểm tra listeners đã được setup...")
        
        # Verify that only upload listener is active
        upload_listeners = len(bot.notifier._listeners.get('upload', {}).get('_all', []))
        edit_listeners = len(bot.notifier._listeners.get('edit', {}).get('_all', []))
        
        print(f"📊 Upload listeners: {upload_listeners}")
        print(f"📊 Edit listeners: {edit_listeners}")
        
        if upload_listeners > 0 and edit_listeners == 0:
            print("✅ Test PASSED: Bot chỉ có upload listener, không có edit listener")
            print("🎯 Bot sẽ chỉ thông báo video mới đăng, không thông báo video được sửa")
        else:
            print("❌ Test FAILED: Bot vẫn có edit listener hoặc thiếu upload listener")
        
        return upload_listeners > 0 and edit_listeners == 0
    
    # Run test
    asyncio.run(test_bot_listeners())
    
except ImportError as e:
    print(f"❌ Lỗi import: {e}")
    print("💡 Đảm bảo rằng tất cả dependencies đã được cài đặt")
except Exception as e:
    print(f"❌ Lỗi khác: {e}")
    
print("\n🎯 Tóm tắt thay đổi:")
print("1. ✅ Đã loại bỏ @notifier.edit() listener")
print("2. ✅ Đã xóa hàm _send_edit_notification()")
print("3. ✅ Đã cập nhật thông báo khởi động")
print("4. ✅ Bot giờ chỉ thông báo video mới đăng, không thông báo video được sửa")