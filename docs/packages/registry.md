# Phân phối Dreamy: GitHub và manifest preset

**Phương án đã chốt: GitHub private + manifest preset. Không dựng registry Dreamy và không publish Dreamy lên OpenUPM.** Repo/license không tự thay đổi khi thêm cấu hình này. Tên file giữ để các link cũ vẫn hoạt động.

## Máy thành viên và CI

1. Cấp quyền đọc từng repo Dreamy cần dùng cho tài khoản GitHub của thành viên. Repo private không tải được chỉ nhờ có URL. Nếu organization yêu cầu SSO, authorize credential theo chính sách organization.
2. Chọn SSH (key do GitHub chấp nhận và SSH agent sẵn sàng) hoặc HTTPS với Git credential manager. Unity gọi Git của máy; `gh auth status` thành công chưa chứng minh tiến trình Git do Unity chạy có credential.
3. Kiểm truy cập bằng `git ls-remote <URL-repo>` trong cùng môi trường chạy Unity. Không ghi token vào URL, manifest, command history hoặc chat. SSH lần đầu cần xác minh host GitHub; không tắt host-key checking.
4. CI dùng credential có quyền đọc tất cả dependency private, lưu trong secret của CI. Một deploy key chỉ cho một repo không tự cấp quyền cho các repo khác. Không truyền key/token qua manifest.

Nguồn: [Unity Git dependencies](https://docs.unity3d.com/6000.0/Documentation/Manual/upm-git.html), [GitHub SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh), [GitHub HTTPS credentials](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git).

## Thêm package vào game khác

Ba bộ dùng ngay: [foundation](manifest-presets/foundation.json), [ui](manifest-presets/ui.json), [economy](manifest-presets/economy.json). Các URL HTTPS được pin; với repo private có thể giữ HTTPS đã cấu hình credential hoặc đổi Dreamy sang SSH. Dependency bên thứ ba giữ nguồn hiện tại.

Ghép `dependencies` vào manifest hiện có; giữ nguyên `scopedRegistries`, `testables` và dependency khác. Có thể dùng helper Python 3.11+ từ template:

```bash
# Xem trước, chưa ghi file. Đường dẫn project được đặt trong dấu nháy nếu có khoảng trắng.
python3 Tools/apply-package-preset.py --preset economy --project "/path/to/MyGame" --transport ssh

# Ghi sau khi xem kết quả; chạy khi Editor của project đích đã đóng.
python3 Tools/apply-package-preset.py --preset economy --project "/path/to/MyGame" --transport ssh --apply
```

Nếu dependency đang có khác preset, helper báo conflict; đọc version/source trước khi thêm `--replace <package-id>` cho từng mục muốn thay. Helper không xóa embedded package, không sửa lock, không gọi Git/network/Unity và không cài framework. Nó chặn embedded package che một dependency của preset và scope registry Dreamy cũ có thể can thiệp phân phối. Không dùng helper để chuyển trực tiếp template đang có nhiều embedded package; việc đó cần migration riêng giữ GUID/provenance.

Sau merge, mở Unity cho UPM resolve và chạy compile/test đúng integration. Commit manifest cùng lock do Unity sinh. Có package/module/version không hợp game mới thì chọn lại trước khi replace, không ép nâng chỉ vì preset có version khác.

## Release và rollback

- Dependency Git phải nằm trực tiếp trong project manifest: Unity không hỗ trợ Git dependency giữa các `package.json`. Vì vậy preset bao gồm cả dependency bắc cầu; chỉ thêm Shop một mình có thể chưa đủ.
- Giữ pin remote hiện tại cho đến khi source patch đã review, kiểm tra consumer và push commit/tag thành công. Không đưa hash chỉ có local hoặc tên branch di động vào preset dùng chung. Các commit hiện có đã push main; xem [commit/artifact ledger](release-preparation.json).
- Không di chuyển/ghi đè tag cũ. Khi cập nhật preset, đối chiếu `package.json` đúng revision, dependency closure và asmdef, rồi resolve/compile consumer riêng, không dùng `Library` hoặc package `file:` của template.
- Trước cập nhật lưu manifest + lock trong Git. Rollback cả hai về baseline trước thay đổi rồi mở Unity resolve lại. Không viết tay lock để giả kết quả resolve.
- Lỗi `repository not found` trên GitHub có thể là thiếu quyền; không kết luận package không tồn tại. Kiểm URL, credential/SSO, quyền repo và revision. Không in credential khi chẩn đoán.

## Visibility và license

Quan sát ngày 2026-12-03: template và 20 repo package Dreamy đang PUBLIC trên GitHub. Người dùng đã chọn **giữ visibility hiện tại; chỉ chuẩn bị hỗ trợ private**. Không thay quyền truy cập hoặc license. Không coi repo public đồng nghĩa có license mã nguồn mở.

OpenUPM vẫn dùng cho MCP/third-party với scope đã có; không thêm `com.dreamy` vào OpenUPM. Nếu sau này cần private registry tự giải dependency, đó là phương án mới cần owner vận hành; không phải đầu việc còn thiếu của đợt này.

## DOTween và UniTask

Giữ hash đã pin và nguồn hiện tại. Không mirror/publish lại third-party hoặc đổi license trong đợt này. Pin revision giúp tái lập dependency, không thay thế quyết định quyền phân phối nếu sau này đổi nguồn.
