# Dreamy UI

Source version `1.2.0`; commit `c97753e8e0a0d9105db89a3b5d049faeecab64b7`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`PanelManager.Create`](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui/blob/c97753e8e0a0d9105db89a3b5d049faeecab64b7/Runtime/Panel/PanelManager.cs)
- [`PanelManager.Show`](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui/blob/c97753e8e0a0d9105db89a3b5d049faeecab64b7/Runtime/Panel/PanelManager.cs)
- [`PanelManager.Close`](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui/blob/c97753e8e0a0d9105db89a3b5d049faeecab64b7/Runtime/Panel/PanelManager.cs)
- [`PanelManager.Get`](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui/blob/c97753e8e0a0d9105db89a3b5d049faeecab64b7/Runtime/Panel/PanelManager.cs)
- [`PanelManager.TryGet`](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui/blob/c97753e8e0a0d9105db89a3b5d049faeecab64b7/Runtime/Panel/PanelManager.cs)

**Asmdef:** `Dreamy.UI.Editor`, `Dreamy.UI.Runtime`, `Dreamy.UI.Presentation`.

**Dependency:** `com.unity.ugui` ≥ 2.0.0, `com.cysharp.unitask` ≥ 2.5.10, `com.demigiant.dotween` ≥ 0.0.3, `com.dreamy.core` ≥ 1.1.2, `com.dreamy.assets` ≥ 1.0.1, `com.unity.inputsystem` ≥ 1.19.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.ui) · [Quy trình package-first](../agents/package-first.md)
