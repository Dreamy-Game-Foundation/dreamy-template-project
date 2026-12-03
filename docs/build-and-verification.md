# Thêm feature và chuẩn bị build

### Quy trình thêm feature

1. Chọn owner của config, save, service và View; kiểm tra package đã có khả năng cần dùng chưa.
2. Tạo script/asmdef trong project hoặc import sample phù hợp, giữ dependency một chiều.
3. Đăng ký config trước bước khởi tạo; nối service qua installer và theo dõi cleanup.
4. Với UI, tạo View/Presenter, đăng ký factory, cấu hình prefab/Addressables và navigation.
5. Thêm audio/feedback, pooling hoặc atlas nếu feature cần.
6. Kiểm tra lỗi và vòng đời: mở/đóng lặp, async bị hủy, dữ liệu thiếu, load/save lỗi và bấm liên tiếp.

### Baseline mobile và build

- Có [Android Development](<../Assets/Settings/Build Profiles/Android Development.asset>) và [Android Release](<../Assets/Settings/Build Profiles/Android Release.asset>) trong Build Profiles. Chọn profile phù hợp rồi kiểm tra setting nền tảng thực tế.
- Kiểm tra scene list: BootstrapScene đầu tiên, MainScene bật; scene thử nghiệm `T` hiện bị tắt trong danh sách build chung.
- Giữ mục tiêu 60 FPS theo GameInit, kiểm tra URP/quality, portrait/layout, safe area và EventSystem trên tỷ lệ màn hình mục tiêu.
- Kiểm tra IL2CPP/ARM64, identifier, version, signing và symbol theo nền tảng/game.
- Build Addressables đúng target/profile; thử trên player, không chỉ Use Asset Database trong Editor.
- Kiểm tra memory của texture/atlas/audio, kích thước bundle, GC, pool và frame time trên thiết bị.
- Shop billing hiện có TODO trong `PurchaseWithBillingAsync` và trả thất bại khi chưa nối SDK. Product ID/giá và các callback entitlement vẫn là dữ liệu/luồng mẫu; hoàn thiện và xác thực giao dịch trước khi phát hành.

Sự hiện diện của profile/sample không phải bằng chứng build Android/iOS hay kiểm tra thiết bị đã thành công. Ghi lại kết quả build và smoke test của chính phiên bản sắp phát hành.

[← Mục lục](../README.md)
