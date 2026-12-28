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
- Kiểm tra scene list: BootstrapScene đầu tiên, MainScene bật; mục `T` đã tắt và đường dẫn scene cũ không còn tồn tại.
- Giữ mục tiêu 60 FPS theo GameInit, kiểm tra URP/quality, portrait/layout, safe area và EventSystem trên tỷ lệ màn hình mục tiêu.
- Kiểm tra IL2CPP/ARM64, identifier, version, signing và symbol theo nền tảng/game.
- Build Addressables đúng target/profile; thử trên player, không chỉ Use Asset Database trong Editor.
- Kiểm tra memory của texture/atlas/audio, kích thước bundle, GC, pool và frame time trên thiết bị.
- **Chặn phát hành khi còn billing giả lập.** Nếu host chưa đăng ký gateway khác, [PurchaseWithBillingAsync](../Assets/_Project/Scripts/Bootstrap/GameInstaller.Features.cs) trả thành công với ID `simulated-iap-*` cho yêu cầu chưa huỷ, kể cả trong Release. Wallet có thể lưu thưởng. Tách gateway demo khỏi Release và xác thực giao dịch trước khi cấp hàng.

Sự hiện diện của profile/sample không phải bằng chứng build Android/iOS hay kiểm tra thiết bị đã thành công. Ghi lại kết quả build và smoke test của chính phiên bản sắp phát hành.

[← Mục lục](../README.md)
