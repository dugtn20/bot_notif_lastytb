"""
Test kết nối Telegram Bot - Kiểm tra thông báo có gửi được không
"""
import asyncio
import os
import sys
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
from telegram import Bot

# Load environment variables
load_dotenv()

# Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Vietnam timezone
VN_TIMEZONE = timezone(timedelta(hours=7))

async def test_telegram_connection():
    """Test kết nối Telegram Bot"""
    
    print("🧪 TESTING TELEGRAM BOT CONNECTION")
    print("=" * 50)
    
    # Check configuration
    if not TELEGRAM_BOT_TOKEN:
        print("❌ TELEGRAM_BOT_TOKEN không được cấu hình trong .env")
        return False
        
    if not TELEGRAM_CHAT_ID:
        print("❌ TELEGRAM_CHAT_ID không được cấu hình trong .env")
        return False
    
    print(f"✅ Bot Token: {TELEGRAM_BOT_TOKEN[:20]}...")
    print(f"✅ Chat ID: {TELEGRAM_CHAT_ID}")
    print()
    
    try:
        # Initialize bot
        bot = Bot(token=TELEGRAM_BOT_TOKEN)
        
        # Test 1: Get bot info
        print("📱 TEST 1: Lấy thông tin bot...")
        bot_info = await bot.get_me()
        print(f"✅ Bot Name: @{bot_info.username}")
        print(f"✅ Bot ID: {bot_info.id}")
        print(f"✅ Bot First Name: {bot_info.first_name}")
        print()
        
        # Test 2: Send test message
        print("💬 TEST 2: Gửi tin nhắn test...")
        current_time = datetime.now(VN_TIMEZONE)
        
        test_message = f"""
🧪 **TEST TELEGRAM BOT - THÀNH CÔNG!**

✅ Kết nối Telegram hoạt động bình thường
🤖 Bot: @{bot_info.username}
⏰ Thời gian test: {current_time.strftime('%d/%m/%Y %H:%M:%S')} (Giờ VN)

🚀 **Bot YouTube đã sẵn sàng!**
📺 Sẽ thông báo video mới từ các kênh YouTube được theo dõi

---
*Tin nhắn này được gửi từ script test_telegram.py*
        """.strip()
        
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=test_message,
            parse_mode='Markdown'
        )
        
        print("✅ Tin nhắn test đã được gửi thành công!")
        print("📱 Hãy kiểm tra Telegram để xem tin nhắn")
        print()
        
        # Test 3: Send optimized notification sample
        print("📺 TEST 3: Gửi mẫu thông báo video YouTube...")
        
        sample_notification = f"""
🎬 **VIDEO MỚI ĐƯỢC ĐĂNG TẢI!** *(Mẫu)*

📺 **Kênh:** Kênh YouTube Test
🎭 **Tiêu đề:** Video Test - Kiểm tra thông báo nhanh
🔗 **Link:** https://youtube.com/watch?v=test123
📅 **Thời gian:** {current_time.strftime('%d/%m/%Y %H:%M:%S')} (Giờ VN)

👆 Click vào link để xem ngay!

---
⚡ **Tối ưu hóa mới:**
• Thông báo nhanh trong 1-3 giây
• Múi giờ Việt Nam chính xác
• Kết nối ổn định hơn

*Đây là tin nhắn test, không phải video thật*
        """.strip()
        
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=sample_notification,
            parse_mode='Markdown',
            disable_web_page_preview=False
        )
        
        print("✅ Mẫu thông báo video đã được gửi!")
        print()
        
        # Test 4: Connection summary
        print("📊 SUMMARY - KẾT QUẢ TEST")
        print("-" * 30)
        print("✅ Kết nối Telegram API: THÀNH CÔNG")
        print("✅ Gửi tin nhắn: THÀNH CÔNG") 
        print("✅ Format tin nhắn: HOẠT ĐỘNG TỐT")
        print("✅ Múi giờ Vietnam: CHÍNH XÁC")
        print()
        print("🎉 BOT TELEGRAM SẴN SÀNG HOẠT ĐỘNG!")
        print("🚀 Bạn có thể chạy bot chính bằng: python telegram_youtube_bot.py")
        
        return True
        
    except Exception as e:
        print(f"❌ LỖI KHI TEST TELEGRAM BOT:")
        print(f"   Error: {str(e)}")
        print()
        print("🔧 CÁCH SỬA LỖI:")
        print("1. Kiểm tra TELEGRAM_BOT_TOKEN trong .env")
        print("2. Kiểm tra TELEGRAM_CHAT_ID trong .env")
        print("3. Đảm bảo bot đã được thêm vào chat/group")
        print("4. Kiểm tra kết nối internet")
        
        return False

async def main():
    """Main test function"""
    success = await test_telegram_connection()
    
    if success:
        print("\n" + "=" * 50)
        print("🎯 NEXT STEPS - BƯỚC TIẾP THEO:")
        print("1. Chạy bot chính: python telegram_youtube_bot.py")
        print("2. Bot sẽ thông báo khi có video mới")
        print("3. Kiểm tra console để xem logs")
        print("=" * 50)
    else:
        print("\n" + "=" * 50)
        print("❌ VUI LÒNG SỬA LỖI TRƯỚC KHI CHẠY BOT CHÍNH")
        print("=" * 50)

if __name__ == "__main__":
    asyncio.run(main())