# Sprite Atlas

Sprite Atlas gom sprite vào texture atlas để giảm đổi texture khi render. Atlas không tự bảo đảm mọi Image chung một draw call: material, mask và thứ tự UI cũng ảnh hưởng batching.

### Tạo và sử dụng

1. Import ảnh dưới dạng **Sprite (2D and UI)**; với sheet, chọn Multiple và slice trong Sprite Editor nếu cần.
2. Tạo **Sprite Atlas** trong Project, đặt vào `_Project/SpriteAtlas`; project hiện dùng atlas V2 (`.spriteatlasv2`).
3. Thêm sprite/folder vào **Objects for Packing**, dùng **Pack Preview** để kiểm tra tên và kết quả pack.
4. Với UI, thường tắt rotation/tight packing và mipmap nếu không cần; chọn padding, kích thước và compression theo chất lượng thực tế trên thiết bị.
5. Chọn một cách quản lý vòng đời: reference trực tiếp từ prefab, hoặc loader giữ atlas đã tải theo address. Kiểm tra bundle dependency trước khi phối hợp cả hai.

### Mẫu Shop trong template

[ShopOfferAtlas](../Assets/_Project/SpriteAtlas/ShopOfferAtlas.spriteatlasv2) chứa icon Gold/Gem; ShopPanel đã gán `Icon Atlas` trong Inspector. Catalog dùng `iconKey` trùng tên sprite, ví dụ `Gold_0`, `Gem_0`.

ShopPanel lấy sprite bằng `GetSprite`, cache clone theo key và truyền xuống item. Clone được dọn khi panel destroy; khi View cache, sprite cache tồn tại cùng panel. Atlas giữ bằng serialized reference, đi kèm dependency của prefab; không release thủ công atlas này. Constant address atlas có sẵn để dùng cho luồng tải khác, nhưng Shop hiện không tải icon qua constant đó.

Khi thêm offer: thêm icon vào folder pack, kiểm tra Pack Preview, điền đúng `iconKey`, kiểm tra fallback và rebuild Addressables content nếu dùng bundle. Nếu thiếu key/atlas/sprite, panel dùng Fallback Icon; nếu không có fallback thì ẩn Image và vẫn hiển thị thông tin offer.

Đọc [README Shop](<../Assets/_Project/_Feature/Shop/README.md>) và [Unity Sprite Atlas](https://docs.unity3d.com/6000.0/Documentation/Manual/class-SpriteAtlas.html).

[← Mục lục](../README.md)
