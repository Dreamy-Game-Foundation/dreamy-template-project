# Đổi template sang màn ngang

Template mặc định portrait. Đây là hướng dẫn chuyển cho game mới; chưa thêm landscape prefab hoặc đổi layout mặc định trong đợt này.

1. Chọn orientation/autorotation tại Player Settings cho platform đích. Không chỉ đổi kích thước Game View.
2. Kiểm CanvasScaler của canvas gốc, reference resolution hiện tại và screen match mode. Chọn reference phù hợp game ngang (ví dụ 1920×1080), rồi điều chỉnh anchor/layout theo nội dung; không chỉ hoán đổi hai số.
3. Fullscreen root/HUD/popup phải nằm dưới safe-area owner; tránh padding safe area hai lần ở nested prefab.
4. Kiểm Settings, Shop, resource holders và popup thiếu tài nguyên. Dùng layout group, min/preferred size và scroll cho nội dung; không hardcode vị trí theo portrait.
5. Tạo variant project-owned nếu cần giữ hai layout. Giữ nested prefab ownership, GUID, Button/TMP binding và presenter factory hiện có.
6. Kiểm camera aspect, touch target và input module; đổi orientation không tự sửa framing gameplay.

## Ma trận nghiệm thu khi thực sự sửa prefab

| Tình huống | Cần kiểm |
| --- | --- |
| Portrait 9:16 | Layout ban đầu không hồi quy |
| Landscape 16:9 | Panel, scroll, popup, holder không tràn/chồng |
| Điện thoại dài | Safe area/notch, vùng thao tác, back |
| Tablet 4:3 | Anchor, khoảng trống, tỉ lệ text |
| Nội dung dài | Localization, giá/số lượng lớn, text scale |

Dùng ảnh Game View/device thật của từng layout đã sửa, kiểm click/Back/open-close và Console. Tài liệu này chưa phải bằng chứng template đã hỗ trợ tốt mọi tỉ lệ; hiện chưa chạy visual/device verification cho landscape.
