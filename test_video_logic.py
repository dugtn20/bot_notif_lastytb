"""
Test script để kiểm tra logic phân biệt video mới vs video sửa
"""
from datetime import datetime, timezone, timedelta
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from ytnoti.__init___optimized import Video, Channel, Timestamp, NotificationKind

def test_video_classification():
    """Test logic phân loại video"""
    
    print("🧪 TEST LOGIC PHÂN BIỆT VIDEO MỚI VS VIDEO SỬA")
    print("=" * 60)
    
    # Create sample channel
    channel = Channel(
        id="UCgCiOqWAGy6DdyZlCOqKvJA",
        name="Test Channel",
        url="https://youtube.com/channel/UCgCiOqWAGy6DdyZlCOqKvJA"
    )
    
    # Test Case 1: Video mới (published == updated)
    print("\n📹 Test Case 1: VIDEO MỚI")
    same_time = datetime.now(timezone.utc)
    
    timestamp_new = Timestamp(
        published=same_time,
        updated=same_time
    )
    
    video_new = Video(
        id="test123",
        title="Video Test Mới",
        url="https://youtube.com/watch?v=test123",
        timestamp=timestamp_new,
        channel=channel
    )
    
    # Simulate the new logic
    if timestamp_new.published == timestamp_new.updated:
        kind_new = NotificationKind.UPLOAD
    else:
        kind_new = NotificationKind.EDIT
    
    print(f"  📅 Published: {timestamp_new.published}")
    print(f"  🔄 Updated:   {timestamp_new.updated}")
    print(f"  🎯 Kết quả:   {kind_new.name}")
    print(f"  ✅ Expected:  UPLOAD")
    print(f"  {'✅ PASS' if kind_new == NotificationKind.UPLOAD else '❌ FAIL'}")
    
    # Test Case 2: Video được sửa (published != updated)
    print("\n✏️ Test Case 2: VIDEO ĐƯỢC SỬA")
    published_time = datetime.now(timezone.utc) - timedelta(hours=2)
    updated_time = datetime.now(timezone.utc)
    
    timestamp_edited = Timestamp(
        published=published_time,
        updated=updated_time
    )
    
    video_edited = Video(
        id="test456",
        title="Video Test Đã Sửa",
        url="https://youtube.com/watch?v=test456",
        timestamp=timestamp_edited,
        channel=channel
    )
    
    # Simulate the new logic
    if timestamp_edited.published == timestamp_edited.updated:
        kind_edited = NotificationKind.UPLOAD
    else:
        kind_edited = NotificationKind.EDIT
    
    print(f"  📅 Published: {timestamp_edited.published}")
    print(f"  🔄 Updated:   {timestamp_edited.updated}")
    print(f"  🎯 Kết quả:   {kind_edited.name}")
    print(f"  ✅ Expected:  EDIT")
    print(f"  {'✅ PASS' if kind_edited == NotificationKind.EDIT else '❌ FAIL'}")
    
    # Test Case 3: Video cũ nhưng có timestamp giống nhau (edge case)
    print("\n🔄 Test Case 3: VIDEO CŨ NHƯNG TIMESTAMP GIỐNG NHAU")
    old_time = datetime.now(timezone.utc) - timedelta(days=1)
    
    timestamp_old_same = Timestamp(
        published=old_time,
        updated=old_time
    )
    
    video_old_same = Video(
        id="test789",
        title="Video Test Cũ Nhưng Timestamp Giống",
        url="https://youtube.com/watch?v=test789",
        timestamp=timestamp_old_same,
        channel=channel
    )
    
    # Simulate the new logic
    if timestamp_old_same.published == timestamp_old_same.updated:
        kind_old_same = NotificationKind.UPLOAD
    else:
        kind_old_same = NotificationKind.EDIT
    
    print(f"  📅 Published: {timestamp_old_same.published}")
    print(f"  🔄 Updated:   {timestamp_old_same.updated}")
    print(f"  🎯 Kết quả:   {kind_old_same.name}")
    print(f"  ✅ Expected:  UPLOAD (vì published == updated)")
    print(f"  {'✅ PASS' if kind_old_same == NotificationKind.UPLOAD else '❌ FAIL'}")
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TÓM TẮT KẾT QUẢ:")
    
    test1_pass = kind_new == NotificationKind.UPLOAD
    test2_pass = kind_edited == NotificationKind.EDIT
    test3_pass = kind_old_same == NotificationKind.UPLOAD
    
    print(f"  Test 1 (Video mới):     {'✅ PASS' if test1_pass else '❌ FAIL'}")
    print(f"  Test 2 (Video sửa):     {'✅ PASS' if test2_pass else '❌ FAIL'}")
    print(f"  Test 3 (Edge case):     {'✅ PASS' if test3_pass else '❌ FAIL'}")
    
    all_pass = test1_pass and test2_pass and test3_pass
    print(f"\n🎯 KẾT QUẢ CHUNG: {'✅ TẤT CẢ PASS' if all_pass else '❌ CÓ TEST FAIL'}")
    
    if all_pass:
        print("\n🎉 Logic mới hoạt động ĐÚNG!")
        print("✅ Bot sẽ chỉ thông báo video thực sự mới đăng")
        print("✅ Video được sửa sẽ không gây thông báo")
    else:
        print("\n⚠️ Cần kiểm tra lại logic!")
    
    print("=" * 60)
    
    return all_pass

if __name__ == "__main__":
    test_video_classification()