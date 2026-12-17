"""Bài thực hành về nhà Session 04 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem, khop
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài.")

k = BaiKiem(__file__, "thực hành về nhà Session 04")
k.bo_khung(tieu_de="Đăng ký gian hàng Hội chợ Sân Trường")
k.dong_the()
k.long_nhau()
k.khong_dung_s03(cho_phep=("minlength",))

DAN_Y = [(1, "Đăng ký gian hàng hội chợ ẩm thực"), (2, "Thông tin chung"), (2, "Loại gian hàng"), (2, "Quy định"),
         (3, "Sau khi đăng ký"), (2, "Đăng ký")]
# Phần mở rộng (không bắt buộc): mục "Hỏi ban tổ chức" đặt ngay sau mục Đăng ký
tieu_de = [(int(n.ten[1]), n.chu()) for n in k.trang.tim("h1", "h2", "h3", "h4", "h5", "h6")]
if any(cap == 2 and khop(chu) == khop("Hỏi ban tổ chức") for cap, chu in tieu_de):
    DAN_Y.append((2, "Hỏi ban tổ chức"))
DAN_Y.append((2, "Liên hệ ban tổ chức"))
k.dan_y(DAN_Y)

# Khung trang
k.vung("header", "Phần đầu trang hiển thị (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng có bốn liên kết tới bốn mục", so_it_nhat=4,
                  cac_lien_ket=[("Thông tin chung", "#thong-tin"), ("Loại gian hàng", "#loai-gian"),
                                ("Quy định", "#quy-dinh"), ("Đăng ký", "#dang-ky")])
k.mot_main()
k.vung("aside", "Nội dung phụ (aside) ngay trong body")
k.vung("footer", "Chân trang (footer) ngay trong body")
k.thu_tu_vung(["header", "main", "aside", "footer"], "Các vùng theo thứ tự: header, main, aside, footer")
k.so_vung("Trang có năm vùng: banner, navigation, main, complementary, contentinfo", dung=5,
          phai_co=("banner", "navigation", "main", "complementary", "contentinfo"))
k.khong_con("div", "Không dùng div", "mọi phần của trang viết bằng thẻ ngữ nghĩa.")
k.noi_dung("hết ngày 5 tháng 12", "strong", "Hạn đăng ký được đánh dấu là nội dung quan trọng")

# Hai bảng ("#": ô tiêu đề; "^": chỗ của ô ở hàng trên trải xuống; "<": chỗ của ô bên trái trải sang)
k.bang("Bảng thông tin chung", vi_tri=0,
       than=[["#Thời gian", "Thứ Bảy 12 và Chủ nhật 13 tháng 12"], ["#Địa điểm", "Sân bóng rổ khu A"],
             ["#Giờ mở cửa", "Từ 16 giờ đến 21 giờ"]])
k.bang("Bảng loại gian hàng", vi_tri=1,
       dau=[["#Loại gian", "#Diện tích", "#Phí một ngày", "#Phí hai ngày"]],
       than=[["Gian câu lạc bộ", "2 m x 2 m", "Miễn phí, cần giấy giới thiệu của khoa", "<"],
             ["Gian nhỏ", "^", "100.000 đồng", "180.000 đồng"],
             ["Gian vừa", "3 m x 2 m", "150.000 đồng", "270.000 đồng"]],
       chan=[["Phí đã gồm một bàn, hai ghế và một ổ điện.", "<", "<", "<"]])
k.danh_sach("ul", ["Chỉ dùng bếp điện hoặc bếp từ, không dùng bếp than.", "Mỗi gian tự mang thùng rác và dọn sạch trước 22 giờ.",
                   "Món bán ra ghi rõ giá trên bảng."], "Ba quy định là danh sách không thứ tự")
k.danh_sach("ol", ["Nhận thư xác nhận trong hai ngày.", "Nộp phí tại văn phòng đoàn khoa.",
                   "Nhận số gian vào chiều thứ Sáu 11 tháng 12."], "Ba việc sau khi đăng ký là danh sách có thứ tự")

# Biểu mẫu đăng ký
k.bieu_mau("Biểu mẫu đăng ký gửi tới /dang-ky-gian-hang bằng post", action="/dang-ky-gian-hang", method="post")
k.o_nhap("ten_gian_hang", "Ô Tên gian hàng: đúng kiểu, có nhãn, bắt buộc", kieu="text", nhan="Tên gian hàng", bat_buoc=True)
k.o_nhap("nguoi_dai_dien", "Ô Người đại diện: đúng kiểu, có nhãn, bắt buộc", kieu="text", nhan="Người đại diện", bat_buoc=True)
k.o_nhap("email", "Ô Email: đúng kiểu, có nhãn, bắt buộc", kieu="email", nhan="Email", bat_buoc=True)
k.o_nhap("so_dien_thoai", "Ô Số điện thoại: đúng kiểu, có nhãn, bắt buộc, mẫu 10 chữ số bắt đầu bằng 0", kieu="tel",
         nhan="Số điện thoại", bat_buoc=True, khop_mau=(["0912345678"], ["091234567", "1912345678"]))
k.danh_sach_chon("loai_gian", "Loại gian: danh sách thả xuống ba lựa chọn",
                 [("gian_clb", "Gian câu lạc bộ"), ("gian_nho", "Gian nhỏ"), ("gian_vua", "Gian vừa")], nhan="Loại gian")
k.nhom_chon("ngay", "Ngày tham gia: hai ô đánh dấu cùng tên trường", kieu="checkbox",
            cac_gia_tri=["thu_bay", "chu_nhat"], cac_nhan=["Thứ Bảy 12 tháng 12", "Chủ nhật 13 tháng 12"])
k.o_nhap("so_nguoi", "Ô Số người trực gian: đúng kiểu, có nhãn, bắt buộc, từ 2 đến 4", kieu="number",
         nhan="Số người trực gian", bat_buoc=True, min="2", max="4")
k.nhom_chon("loai_bep", "Loại bếp: ba nút chọn một cùng nhóm, bắt buộc chọn", kieu="radio",
            cac_gia_tri=["bep_dien", "bep_tu", "khong_bep"], cac_nhan=["Bếp điện", "Bếp từ", "Không cần bếp"], bat_buoc=True)
k.o_nhap("mo_ta", "Ô Mô tả món bán: vùng văn bản nhiều dòng, có nhãn, bắt buộc", kieu="textarea", nhan="Mô tả món bán", bat_buoc=True)
k.nut("submit", "Gửi đăng ký", "Nút Gửi đăng ký gửi biểu mẫu")
k.nut("reset", "Nhập lại", "Nút Nhập lại đưa các ô về giá trị ban đầu")
k.o_trong_bieu_mau()
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()

# Quy tắc chung
k.head_dung_cho()
k.khong_div_thay_vung()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_bang()
k.ket_luan()
