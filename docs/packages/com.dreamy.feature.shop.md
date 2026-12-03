# Dreamy Shop

Source version `0.3.1`; commit `3822cbaa6515168ff3fb9fa7254a4818d55cc736`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`ShopInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop/blob/3822cbaa6515168ff3fb9fa7254a4818d55cc736/Runtime/Installation/ShopInstaller.cs)
- [`ShopInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop/blob/3822cbaa6515168ff3fb9fa7254a4818d55cc736/Runtime/Installation/ShopInstaller.cs)
- [`ShopModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop/blob/3822cbaa6515168ff3fb9fa7254a4818d55cc736/Runtime/Domain/ShopModel.cs)
- [`ShopModel.Purchase`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop/blob/3822cbaa6515168ff3fb9fa7254a4818d55cc736/Runtime/Domain/ShopModel.cs)
- [`ShopModel.PurchaseAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop/blob/3822cbaa6515168ff3fb9fa7254a4818d55cc736/Runtime/Domain/ShopModel.cs)

**Asmdef:** `Dreamy.Shop.UI.Integration`, `Dreamy.Shop.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.8.0, `com.dreamy.feature` ≥ 0.2.0, `com.dreamy.ui` ≥ 1.0.5, `com.cysharp.unitask` ≥ 2.5.10, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.dreamy.feedback` ≥ 0.4.1.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.shop) · [Quy trình package-first](../agents/package-first.md)
