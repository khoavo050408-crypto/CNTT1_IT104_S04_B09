# S04-B09 [Xuất sắc] Trang đăng ký gian hàng Hội chợ ẩm thực Sân Trường

- Mức độ: Xuất sắc (EXCELLENT) · Thời gian dự kiến: 120 phút · Mức AI: phần chính AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi); phần mở rộng AI-2 kèm nhật ký
- Kiến thức: Session 01 (bảng, danh sách, đánh dấu chữ quan trọng), Session 03 (thẻ ngữ nghĩa, biểu mẫu, xác thực) và `minlength`

Tệp phát: `S04_B09.zip`, giải nén rồi mở thư mục `S04_B09/bai_09` (link tải gắn trên LMS)

## 1. Bối cảnh

Đoàn khoa tổ chức Hội chợ ẩm thực Sân Trường hai buổi tối cuối tuần. Năm ngoái các câu lạc bộ đăng ký gian hàng bằng tin nhắn: gian nào cũng xin "gian to", nhiều nhóm quên ghi số điện thoại, có nhóm mang bếp than tới bị trả về, có nhóm tưởng gian câu lạc bộ cũng phải nộp phí. Năm nay ban tổ chức muốn một trang có đủ thông tin, bảng phí và phiếu đăng ký; phiếu chặn ngay những ô thiếu hoặc sai dạng. Thông tin của người đại diện không được hiện trên thanh địa chỉ. Ban tổ chức nhờ bạn dựng trang.

Đoàn khoa, hội chợ và mọi tên trong bài là hư cấu.

Mục tiêu: dựng một trang nhiều phần có khung bằng thẻ ngữ nghĩa đủ năm vùng, không dùng `div`; hai bảng dữ liệu, trong đó một bảng có đầu bảng, thân bảng, chân bảng, một ô gộp hàng và một ô gộp cột; một biểu mẫu đăng ký có xác thực, gửi bằng phương thức phù hợp; tự kiểm bằng script, trình kiểm W3C, gửi thử và ngăn Accessibility.

## 2. Bạn nhận được

- `starter/index.html`: bộ khung tối thiểu.
- `starter/noi_dung.txt`: toàn bộ chữ của trang.
- `starter/nhat_ky.md`: mẫu nhật ký, chỉ dùng nếu làm phần mở rộng.
- `kiem_tra.py`; ảnh mẫu `mau/mau_390.png`, `mau/mau_1280.png`. Thư mục `cong_cu` nằm cạnh thư mục `bai_09`, giữ nguyên.
- Bảng các ô của biểu mẫu:

  | Nhãn | `id` | `name` | Quy định của ban tổ chức |
  |---|---|---|---|
  | Tên gian hàng | `ten-gian-hang` | `ten_gian_hang` | Bắt buộc; từ 3 đến 40 ký tự; chữ gợi ý `Ví dụ: Góc Chè Khúc Bạch` |
  | Người đại diện | `nguoi-dai-dien` | `nguoi_dai_dien` | Bắt buộc; ít nhất 2 ký tự |
  | Email | `email` | `email` | Bắt buộc; trình duyệt tự kiểm dạng thư điện tử; chữ gợi ý `ten@example.com` |
  | Số điện thoại | `so-dien-thoai` | `so_dien_thoai` | Bắt buộc; đúng 10 chữ số, chữ số đầu là 0; chữ gợi ý `0912345678` |
  | Loại gian | `loai-gian-dang-ky` | `loai_gian` | Chọn trong danh sách thả xuống: Gian câu lạc bộ (`gian_clb`), Gian nhỏ (`gian_nho`), Gian vừa (`gian_vua`) |
  | Thứ Bảy 12 tháng 12, Chủ nhật 13 tháng 12 | `thu-bay`, `chu-nhat` | `ngay` | Đánh dấu một hoặc cả hai ngày; giá trị gửi đi `thu_bay`, `chu_nhat` |
  | Số người trực gian | `so-nguoi` | `so_nguoi` | Bắt buộc; số từ 2 đến 4; giá trị ban đầu 2 |
  | Bếp điện, Bếp từ, Không cần bếp | `bep-dien`, `bep-tu`, `khong-bep` | `loai_bep` | Chọn đúng một, bắt buộc; giá trị gửi đi `bep_dien`, `bep_tu`, `khong_bep` |
  | Mô tả món bán | `mo-ta` | `mo_ta` | Bắt buộc; viết được nhiều dòng; từ 20 đến 300 ký tự; chữ gợi ý `Ví dụ: chè khúc bạch, trà tắc; giá từ 15.000 đồng` |

  Câu "Ngày tham gia:" và "Loại bếp:" đứng đầu đoạn văn chứa các lựa chọn của chúng. Với kiến thức đã học, trình duyệt không bắt được "đánh dấu ít nhất một trong hai ô"; ban tổ chức sẽ kiểm việc đó khi nhận phiếu, nên hai ô ngày không ghi thuộc tính bắt buộc.

## 3. Việc cần làm

Dựng trang chứa đủ nội dung của `noi_dung.txt`, không đổi câu chữ, theo đúng thứ tự trong tệp. Tên trang trên tab: "Đăng ký gian hàng Hội chợ Sân Trường".

1. Phần đầu trang hiển thị: tên hội chợ, rồi thanh điều hướng có bốn liên kết tới bốn mục của nội dung chính:

   | Chữ bấm | `id` của mục đích |
   |---|---|
   | Thông tin chung | `thong-tin` |
   | Loại gian hàng | `loai-gian` |
   | Quy định | `quy-dinh` |
   | Đăng ký | `dang-ky` |

2. Nội dung chính: tiêu đề của trang, câu giới thiệu (trong câu này chỉ cụm ghi ngày hạn đăng ký là điều không được bỏ sót), rồi bốn mục theo thứ tự trên. Mục "Quy định" có một mục con "Sau khi đăng ký".
3. Mục "Thông tin chung": bảng thứ nhất dưới đây. Mỗi hàng có tên ở ô đầu; bảng này không có hàng tên cột.
4. Mục "Loại gian hàng": bảng thứ hai dưới đây, đủ ba phần của bảng.
5. Mục "Quy định": ba quy định không có thứ tự; mục con "Sau khi đăng ký": ba việc làm lần lượt.
6. Mục "Đăng ký": biểu mẫu gửi tới địa chỉ nhận `/dang-ky-gian-hang`, các ô theo bảng ở mục 2 của đề, theo đúng thứ tự; cuối biểu mẫu là nút "Gửi đăng ký" và nút "Nhập lại" đưa mọi ô về giá trị ban đầu.
7. Nội dung phụ "Liên hệ ban tổ chức" nằm ngoài nội dung chính, sau nó; rồi chân trang một câu.

**Bảng thứ nhất (Thông tin chung).**

| | |
|---|---|
| Thời gian | Thứ Bảy 12 và Chủ nhật 13 tháng 12 |
| Địa điểm | Sân bóng rổ khu A |
| Giờ mở cửa | Từ 16 giờ đến 21 giờ |

**Bảng thứ hai (Loại gian hàng).**

| Loại gian | Diện tích | Phí một ngày | Phí hai ngày |
|---|---|---|---|
| Gian câu lạc bộ | 2 m x 2 m | Miễn phí, cần giấy giới thiệu của khoa (một ô rộng hai cột) | |
| Gian nhỏ | (chung ô với hàng trên) | 100.000 đồng | 180.000 đồng |
| Gian vừa | 3 m x 2 m | 150.000 đồng | 270.000 đồng |
| Phí đã gồm một bàn, hai ghế và một ổ điện. (ghi chú, một ô rộng cả 4 cột) | | | |

- Gian câu lạc bộ và gian nhỏ cùng diện tích: chữ "2 m x 2 m" chỉ viết một lần, trong một ô cao hai hàng.
- Gian câu lạc bộ không có phí: hai chỗ phí là một ô.
- Câu về những thứ đã gồm trong phí là ghi chú của cả bảng.

Quy định kỹ thuật: chỉ dùng kiến thức Session 01, Session 03 và `minlength`. Không CSS (kể cả thuộc tính `style`), không JavaScript, không ARIA, không thẻ và thuộc tính chưa học (`fieldset`, `legend`, `caption`, `checked`, `selected`, `title`...), không thẻ và thuộc tính trình bày đã lỗi thời, không dùng `table` để xếp bố cục, không `div`. Thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; một `h1`, cấp tiêu đề không nhảy bậc; `id` nối bằng gạch ngang, `name` nối bằng gạch dưới; nhãn đứng riêng, gắn với ô bằng `for` trùng `id`; mỗi nhãn và ô (hoặc nhóm lựa chọn) nằm trong một đoạn văn; tệp lưu bằng bảng mã UTF-8. Làm ngay trong `starter/index.html`.

**Phần mở rộng (tùy chọn, Mức AI: AI-2).** Ban tổ chức muốn thêm mục "Hỏi ban tổ chức" đặt ngay sau mục "Đăng ký" trong nội dung chính: một biểu mẫu thứ hai gửi tới `/hoi-dap` có ô thư điện tử của người hỏi, ô câu hỏi viết được nhiều dòng (tối đa 300 ký tự) và nút "Gửi câu hỏi"; cả hai ô bắt buộc.

- Được nhờ một trợ lý AI viết phần mã của mục này. Bạn chịu trách nhiệm về kết quả: mục mới chỉ được dùng kiến thức của buổi, theo quy ước mã của môn, và `id` không trùng với `id` đã có trong trang.
- Kiểm phần AI viết bằng bốn cách như mục 5, rồi điền `starter/nhat_ky.md` (thay các dấu `...`, không đổi tên tệp): ít nhất 3 dòng giữ - sửa - loại bỏ, trong đó ít nhất 1 dòng "Sửa" hoặc "Loại bỏ" nếu AI viết điều không hợp phạm vi của buổi (ví dụ `div`, `fieldset`, `role`, nhãn bọc ô). Cuối nhật ký ghi câu lệnh bạn đã gửi cho AI.
- Không làm phần mở rộng thì không cần điền và không cần nộp `nhat_ky.md`; không mất điểm phần chính.

## 4. Kết quả mong đợi

Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

![Giao diện mẫu ở 390 px](mau/mau_390.png)

![Giao diện mẫu ở 1280 px](mau/mau_1280.png)

Ví dụ để tự soát:

| Điều cần soát | Kết quả đúng |
|---|---|
| Đọc riêng các tiêu đề | Đăng ký gian hàng hội chợ ẩm thực; Thông tin chung; Loại gian hàng; Quy định (Sau khi đăng ký); Đăng ký; Liên hệ ban tổ chức |
| Đếm cột hàng "Gian nhỏ" | 3 ô viết trong hàng cộng 1 cột do ô diện tích ở hàng trên trải xuống là 4 cột |
| Ngăn Accessibility | 5 vùng: banner, navigation, main, complementary, contentinfo |
| Gửi thử đủ và đúng (mở tệp trực tiếp) | Địa chỉ chuyển tới `file:///<ổ đĩa>:/dang-ky-gian-hang`, không có dữ liệu trên địa chỉ |
| Mô tả món chỉ gõ "Chè khúc bạch" (13 ký tự) | Bị chặn ở ô Mô tả món bán |
| Số người trực gian 1 | Bị chặn ở ô Số người trực gian |
| Không đánh dấu ngày nào | Vẫn gửi được (ban tổ chức tự kiểm khi nhận phiếu) |

## 5. Tự kiểm trước khi nộp

Cách chạy script:

1. VS Code: File, Open Folder, mở thư mục `bai_09`.
2. Menu Terminal, New Terminal.
3. Gõ `python kiem_tra.py` rồi Enter. Windows báo không có lệnh `python` thì thử `py kiem_tra.py`; macOS thử `python3 kiem_tra.py`.

Tự kiểm:

1. Script: sửa tới khi mọi mục đạt.
2. Trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"): không lỗi và không cảnh báo. Bảng lệch số cột chỉ là cảnh báo, vẫn phải sửa.
3. Gửi thử: mở `index.html` trực tiếp bằng trình duyệt, thử các dòng của bảng trên; gõ các ô chữ bằng bàn phím.
4. Ngăn Accessibility: 5 vùng; tên của từng ô trùng chữ của nhãn.
5. Chế độ thiết bị 390 px: đọc được, không phải cuộn ngang; xem lại ở 1280 px.

Giảng viên chấm thêm bằng một bộ kiểm riêng: số ký tự tối thiểu và tối đa, chữ gợi ý, giá trị ban đầu, ô không được bắt buộc, phạm vi của chỗ đánh dấu quan trọng, bảng và biểu mẫu nằm đúng mục, thứ tự các ô.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S04_B09` (ví dụ `CNTT1_IT104_S04_B09`). Gốc kho là nội dung thư mục `starter` sau khi làm: `index.html`, và `nhat_ky.md` nếu có làm phần mở rộng. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
