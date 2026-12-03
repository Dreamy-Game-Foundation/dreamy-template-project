# Tài liệu và code nên đọc tiếp

- [Bootstrap](../Assets/_Project/Scripts/Bootstrap/README.md).
- [Home MVP](../Assets/_Project/Scripts/Home/HomePresenter.cs) và [navigation](../Assets/_Project/Scripts/Home/HomeNavigator.cs).
- [Shop Feature](<../Assets/_Project/_Feature/Shop/README.md>).
- [Settings Feature](<../Assets/_Project/_Feature/Settings/README.md>).
- [Economy — Wallet Demo](<../Assets/_Project/_Feature/Economy/Wallet Demo/README.md>).
- [Economy — Resource Holders](<../Assets/_Project/_Feature/Economy/Resource Holders/README.md>).
- [Feedback cơ bản](<../Assets/_Project/_Feature/Feedback/Basic Feedback/README.md>).
- README, Samples và source của từng package trong Package Manager để đối chiếu API của bản đang cài.

### Kiểm tra tích hợp sau cập nhật 2026-11-10

Audio 1.0.5 sửa waveform trong Editor; giữ AudioBootstrap hiện có trong BootstrapScene, GameInstaller chỉ đăng ký service do Audio sở hữu. Economy 0.8.1 và Feedback 0.4.1 không đổi runtime/save contract. Tiếp tục dùng một wallet chung, hoãn refresh riêng holder thưởng trong lúc IconFly và giải phóng scope khi đóng/dispose Shop. Không import lại sample chỉ để đổi tên thư mục phiên bản vì các prefab tích hợp đang giữ GUID/binding riêng.

Editor Tools 1.2.0 yêu cầu Unity 6000.4, cung cấp Package Manager và Game View Screenshot. Giữ Runtime asmdef độc lập với Editor Tools; output screenshot nằm ngoài Git. Các bản sample đã import giữ đường dẫn lịch sử và GUID của template.

[← Mục lục](../README.md)
