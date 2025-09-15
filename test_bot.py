"""
Script test đơn giản để kiểm tra bot Telegram YouTube
"""
import asyncio
import logging
import pathlib
from dotenv import load_dotenv

# Load environment variables với đường dẫn tuyệt đối
env_path = pathlib.Path(__file__).parent / '.env'
load_dotenv(env_path)

from telegram_youtube_bot import YouTubeTelegramBot

# Setup logging
logging.basicConfig(level=logging.INFO)

async def test_bot():
    """Test bot functionality."""
    print("🧪 Bắt đầu test bot...")
    
    try:
        bot = YouTubeTelegramBot()
        print("✅ Bot đã được khởi tạo thành công")
        
        # Test Telegram connection
        bot_info = await bot.telegram_bot.get_me()
        print(f"✅ Kết nối Telegram OK: @{bot_info.username}")
        
        # Send test message
        await bot.telegram_bot.send_message(
            chat_id=bot.chat_id,
            text="🧪 Test message - Bot hoạt động bình thường!"
        )
        print("✅ Gửi tin nhắn test thành công")
        
        print(f"✅ Sẽ theo dõi {len(bot.channel_ids)} kênh YouTube")
        for channel_id in bot.channel_ids:
            print(f"   📺 {channel_id}")
        
        print("\n🚀 Mọi thứ đã sẵn sàng! Bạn có thể chạy bot bằng lệnh:")
        print("python telegram_youtube_bot.py")
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        print("\n🔧 Vui lòng kiểm tra:")
        print("1. File .env đã được cấu hình đúng")
        print("2. Telegram bot token hợp lệ")
        print("3. Chat ID chính xác")
        print("4. ngrok auth token đã được đặt")

if __name__ == "__main__":
    asyncio.run(test_bot())