"""
Test script để kiểm tra bot Telegram có hoạt động không
"""
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from telegram import Bot

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

# Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

async def test_telegram_bot():
    """Test kết nối và gửi tin nhắn đến bot Telegram"""
    
    print("🤖 Bắt đầu test bot Telegram...")
    
    # Kiểm tra environment variables
    if not TELEGRAM_BOT_TOKEN:
        print("❌ TELEGRAM_BOT_TOKEN không được thiết lập trong file .env")
        print("💡 Hãy tạo file .env và thêm TELEGRAM_BOT_TOKEN=your_bot_token")
        return False
    
    if not TELEGRAM_CHAT_ID:
        print("❌ TELEGRAM_CHAT_ID không được thiết lập trong file .env")
        print("💡 Hãy thêm TELEGRAM_CHAT_ID=your_chat_id vào file .env")
        return False
    
    print(f"✅ Bot Token: {TELEGRAM_BOT_TOKEN[:10]}...")
    print(f"✅ Chat ID: {TELEGRAM_CHAT_ID}")
    
    try:
        # Tạo bot instance
        bot = Bot(token=TELEGRAM_BOT_TOKEN)
        
        # Test 1: Kiểm tra thông tin bot
        print("\n🔍 Test 1: Kiểm tra thông tin bot...")
        bot_info = await bot.get_me()
        print(f"✅ Bot name: @{bot_info.username}")
        print(f"✅ Bot ID: {bot_info.id}")
        print(f"✅ Bot first name: {bot_info.first_name}")
        
        # Test 2: Gửi tin nhắn text đơn giản
        print("\n📤 Test 2: Gửi tin nhắn text đơn giản...")
        test_message = """
🧪 **TEST MESSAGE**

Đây là tin nhắn test để kiểm tra bot Telegram.

⏰ Thời gian: """ + str(asyncio.get_event_loop().time()) + """

✅ Nếu bạn nhận được tin nhắn này, bot đang hoạt động bình thường!
        """.strip()
        
        message = await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=test_message,
            parse_mode='Markdown'
        )
        print(f"✅ Đã gửi tin nhắn thành công! Message ID: {message.message_id}")
        
        # Test 3: Gửi tin nhắn với MarkdownV2 (giống như bot thật)
        print("\n📤 Test 3: Gửi tin nhắn với MarkdownV2...")
        markdown_message = """
🎬 *TEST VIDEO MỚI ĐƯỢC ĐĂNG TẢI\\!*

📺 *Kênh:* Test Channel
🎭 *Tiêu đề:* Video Test Title
🔗 *Link:* https://youtube\\.com/watch?v\\=test123
📅 *Thời gian:* 2025\\-09\\-15 12:00:00 \\(UTC\\+7\\)

👆 Đây là test message với format giống như thông báo video thật\\!
        """.strip()
        
        message2 = await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=markdown_message,
            parse_mode='MarkdownV2',
            disable_web_page_preview=False
        )
        print(f"✅ Đã gửi tin nhắn MarkdownV2 thành công! Message ID: {message2.message_id}")
        
        # Test 4: Kiểm tra chat info
        print("\n🔍 Test 4: Kiểm tra thông tin chat...")
        try:
            chat = await bot.get_chat(TELEGRAM_CHAT_ID)
            print(f"✅ Chat type: {chat.type}")
            if hasattr(chat, 'title') and chat.title:
                print(f"✅ Chat title: {chat.title}")
            if hasattr(chat, 'username') and chat.username:
                print(f"✅ Chat username: @{chat.username}")
        except Exception as e:
            print(f"⚠️ Không thể lấy thông tin chat: {e}")
        
        print("\n🎉 TẤT CẢ TESTS ĐỀU THÀNH CÔNG!")
        print("✅ Bot Telegram đang hoạt động bình thường")
        print("✅ Có thể gửi tin nhắn đến chat/group đã chỉ định")
        print("✅ Hỗ trợ cả Markdown và MarkdownV2 formatting")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Lỗi khi test bot: {e}")
        print("\n🔧 Các bước khắc phục:")
        print("1. Kiểm tra TELEGRAM_BOT_TOKEN có đúng không")
        print("2. Kiểm tra TELEGRAM_CHAT_ID có đúng không")
        print("3. Đảm bảo bot đã được thêm vào group/chat")
        print("4. Đảm bảo bot có quyền gửi tin nhắn")
        
        return False

async def main():
    """Hàm main"""
    print("=" * 60)
    print("🧪 TELEGRAM BOT TEST SCRIPT")
    print("=" * 60)
    
    success = await test_telegram_bot()
    
    print("\n" + "=" * 60)
    if success:
        print("🎯 KẾT QUẢ: THÀNH CÔNG ✅")
        print("Bot Telegram sẵn sàng để sử dụng!")
    else:
        print("🎯 KẾT QUẢ: THẤT BẠI ❌")
        print("Vui lòng kiểm tra cấu hình và thử lại!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())