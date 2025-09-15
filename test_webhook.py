"""
Test webhook để mô phỏng thông báo từ YouTube
"""
import asyncio
import httpx

async def test_webhook():
    """Test gửi webhook giống YouTube"""
    
    # Webhook URL của bot (thay bằng URL hiện tại)
    webhook_url = "https://1e3ecb392bfe.ngrok-free.app"
    
    # XML payload giống YouTube gửi
    xml_payload = '''<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns:yt="http://www.youtube.com/xml/schemas/2015" xmlns="http://www.w3.org/2005/Atom">
  <link rel="hub" href="https://pubsubhubbub.appspot.com"/>
  <link rel="self" href="https://www.youtube.com/xml/feeds/videos.xml?channel_id=UCgCiOqWAGy6DdyZlCOqKvJA"/>
  <title>YouTube video feed</title>
  <updated>2025-09-15T20:10:00+00:00</updated>
  <entry>
    <id>yt:video:TEST_VIDEO_ID</id>
    <yt:videoId>TEST_VIDEO_ID</yt:videoId>
    <yt:channelId>UCgCiOqWAGy6DdyZlCOqKvJA</yt:channelId>
    <title>Test Shorts Video</title>
    <link rel="alternate" href="http://www.youtube.com/watch?v=TEST_VIDEO_ID"/>
    <author>
     <name>Dương Việt Dũng</name>
     <uri>http://www.youtube.com/channel/UCgCiOqWAGy6DdyZlCOqKvJA</uri>
    </author>
    <published>2025-09-15T20:10:00+00:00</published>
    <updated>2025-09-15T20:10:00+00:00</updated>
  </entry>
</feed>'''
    
    print(f"📤 Gửi test webhook tới: {webhook_url}")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                webhook_url,
                content=xml_payload,
                headers={'Content-Type': 'application/atom+xml'}
            )
            
            print(f"📡 Response status: {response.status_code}")
            print(f"📝 Response text: {response.text}")
            
            if response.status_code == 204:
                print("✅ Webhook test thành công! Bot đã xử lý thông báo.")
            else:
                print("❌ Webhook test thất bại!")
                
        except Exception as e:
            print(f"❌ Lỗi khi test webhook: {e}")

if __name__ == "__main__":
    asyncio.run(test_webhook())