"""
Test webhook - Gửi thông báo giả để test bot
"""
import asyncio
import httpx
from datetime import datetime, timezone, timedelta

# Vietnam timezone
VN_TIMEZONE = timezone(timedelta(hours=7))

async def test_webhook():
    """Gửi webhook test đến bot"""
    
    # URL webhook từ logs bot (thay bằng URL thực tế)
    webhook_url = "https://cb7c168eb77f.ngrok-free.app"
    
    # Tạo XML payload giả lập thông báo YouTube
    current_time = datetime.now(timezone.utc)
    vn_time = current_time.astimezone(VN_TIMEZONE)
    
    xml_payload = f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns:yt="http://www.youtube.com/xml/schemas/2015" xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <yt:videoId>TEST_VIDEO_123</yt:videoId>
    <yt:channelId>UCgCiOqWAGy6DdyZlCOqKvJA</yt:channelId>
    <title>🧪 Video Test - Bot Tối Ưu Hóa Hoạt Động!</title>
    <link rel="alternate" href="https://www.youtube.com/watch?v=TEST_VIDEO_123"/>
    <author>
      <name>Test Channel</name>
      <uri>https://www.youtube.com/channel/UCgCiOqWAGy6DdyZlCOqKvJA</uri>
    </author>
    <published>{current_time.strftime('%Y-%m-%dT%H:%M:%S+00:00')}</published>
    <updated>{current_time.strftime('%Y-%m-%dT%H:%M:%S+00:00')}</updated>
  </entry>
</feed>"""
    
    try:
        print("🧪 TESTING WEBHOOK - Gửi thông báo test đến bot...")
        print(f"📡 Webhook URL: {webhook_url}")
        print(f"⏰ Thời gian test: {vn_time.strftime('%d/%m/%Y %H:%M:%S')} (Giờ VN)")
        print()
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                webhook_url,
                content=xml_payload,
                headers={
                    "Content-Type": "application/atom+xml",
                    "User-Agent": "FeedFetcher-Google"
                }
            )
            
            print(f"📊 Response Status: {response.status_code}")
            
            if response.status_code == 204:
                print("✅ Webhook test THÀNH CÔNG!")
                print("📱 Hãy kiểm tra Telegram để xem thông báo test")
                print()
                print("🎯 Kết quả mong đợi:")
                print("   - Thông báo video test xuất hiện trong Telegram")
                print("   - Thời gian hiển thị theo múi giờ VN")
                print("   - Format thông báo đẹp với emoji")
            else:
                print(f"⚠️ Response không như mong đợi: {response.status_code}")
                print(f"Response: {response.text}")
                
    except Exception as e:
        print(f"❌ Lỗi khi test webhook: {e}")
        print("💡 Có thể bot chưa sẵn sàng hoặc URL webhook sai")

async def main():
    print("🧪 WEBHOOK TEST TOOL")
    print("=" * 40)
    print("⚠️  LƯU Ý: Đảm bảo bot đang chạy trước khi test!")
    print("=" * 40)
    print()
    
    await test_webhook()
    
    print()
    print("📋 HƯỚNG DẪN:")
    print("1. Nếu test thành công → Bot hoạt động tốt")
    print("2. Nếu test thất bại → Kiểm tra bot có đang chạy không")
    print("3. Để test thật → Chờ video mới từ kênh YouTube")

if __name__ == "__main__":
    asyncio.run(main())