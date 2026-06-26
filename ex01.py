from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

# PHẦN 1: PHÂN TÍCH LỖI (LEGACY CODE)
# Code cũ:
#   @app.get("/getStudents")
#   def get_students():
#       return "Danh sach sinh vien: " + str(students)
#
# 1. Trace luồng xử lý khi gọi /getStudents:
#    - Client gửi HTTP GET tới "/getStudents".
#    - FastAPI khớp route, gọi hàm get_students().
#    - Hàm thực hiện str(students) -> chuyển list ["An","Binh","Cuong"]
#      thành chuỗi "['An', 'Binh', 'Cuong']".
#    - Sau đó nối (concat) với "Danh sach sinh vien: " bằng dấu "+".
#    - Kết quả trả về là MỘT CHUỖI DUY NHẤT (string), không phải JSON array.
#    - FastAPI nhận giá trị trả về là str, nên serialize nó thành
#      một JSON string (có dấu nháy kép bao quanh), ví dụ:
#      "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
#
# 2. Vì sao FastAPI không nên trả về string trong API JSON:
#    - Mặc định FastAPI dùng JSONResponse để serialize giá trị trả về.
#    - Nếu hàm return một string, FastAPI sẽ trả về JSON kiểu string
#      (một chuỗi văn bản), KHÔNG phải JSON array/object có cấu trúc.
#    - Frontend mong đợi nhận một JSON array (kiểu list) để có thể
#      lặp (loop), parse, hoặc bind trực tiếp vào UI (table, list view...).
#    - Khi nhận về string, frontend phải tự parse lại bằng tay
#      (cắt chuỗi, regex...) -> dễ lỗi, không chuẩn, không bền vững.
#    - Việc dùng str(students) còn làm mất cấu trúc dữ liệu gốc:
#      list các tên sinh viên bị "đóng băng" thành text, không còn
#      là kiểu dữ liệu mà JSON hiểu (array of string).
#    - Ngoài ra, việc nối chuỗi mô tả ("Danh sach sinh vien: ") vào
#      cùng dữ liệu làm lẫn lộn giữa "thông tin hiển thị" (UI text)
#      và "dữ liệu" (data) - đây là điều API REST cần tránh.
#
# 3. Lỗi trong thiết kế REST endpoint (naming convention):
#    - Endpoint "/getStudents":
#        + Dùng "get" trong tên endpoint là dư thừa, vì HTTP method
#          GET đã thể hiện rõ hành động "lấy dữ liệu" rồi.
#        + Dùng camelCase ("getStudents") không đúng convention REST,
#          REST thường dùng danh từ số nhiều, viết thường, có thể
#          phân tách bằng dấu gạch ngang nếu cần (kebab-case).
#        + Endpoint REST nên đặt theo TÀI NGUYÊN (resource), không
#          theo HÀNH ĐỘNG (action). Ví dụ đúng: "/students".
#    - Theo bối cảnh nghiệp vụ đã cho, API chuẩn phải là "/students",
#      không phải "/getStudents".
#
# PHẦN 2: SỬA LỖI
# - Đổi endpoint từ "/getStudents" -> "/students" (chuẩn RESTful,
#   đặt theo tài nguyên, không lặp lại HTTP method trong tên).
# - Trả về trực tiếp list "students" (không str(), không nối chuỗi).
#   FastAPI sẽ tự động serialize list[str] thành JSON array chuẩn:
#   ["An", "Binh", "Cuong"]
# - Không còn string concat ("+ str(students)") trong việc trả dữ liệu.


@app.get("/students")
def get_students():
    return students