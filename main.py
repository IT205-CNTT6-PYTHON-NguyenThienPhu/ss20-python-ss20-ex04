# 1 phân tích thiết kế
# sinh viên thực hiện: nguyễn thiên phú
# mã số sinh viên: n25dtcn044
# kế hoạch tái cấu trúc:
# - quy tắc đặt tên: dùng kiểu chữ thường cách nhau bằng dấu gạch dưới cho biến và hàm.
# - chú thích hàm: viết mô tả ngắn gọn ở đầu mỗi hàm để biết hàm làm gì.
# - nguyên lý đơn nhiệm: mỗi hàm chỉ giải quyết đúng một chức năng duy nhất trong menu.
# chiến lược ghi nhật ký:
# - cấu hình lưu vào file có tên là roster_app.log.
# - định dạng lưu: thời gian đến mức độ cảnh báo đến nội dung chi tiết.
# phân tích luồng xử lý cho hàm cập nhật trạng thái tuyển thủ:
# - đầu vào: danh sách chứa dữ liệu đội hình.
# - đầu ra: không trả về giá trị, chỉ cập nhật trực tiếp vào danh sách gốc.
# - bẫy lỗi: 
#   + lỗi không tìm thấy mã tuyển thủ thì báo lỗi.
#   + lỗi nhập sai kiểu dữ liệu chữ thay vì số khi đổi lương thì dùng lệnh try except để bắt.
#   + lỗi nhập số âm thì dùng vòng lặp bắt nhập lại.
# - mã giả:
#   nhập mã tuyển thủ
#   tìm mã trong danh sách
#   nếu không thấy thì báo lỗi và dừng
#   nếu thấy thì in thông tin hiện tại
#   hỏi người dùng muốn đổi lương hay đổi trạng thái thi đấu
#   nếu chọn đổi lương thì cho nhập lương mới và kiểm tra dữ liệu
#   nếu chọn đổi trạng thái thì cho chọn dự bị hoặc thi đấu chính
#   lưu lại và ghi nhật ký

# phần code
import logging
import unittest

# cấu hình ghi log
import logging
import os  # Thêm thư viện này để xử lý thư mục
import unittest

# Tự động tạo folder tên là 'logs' nếu trên máy chưa có
if not os.path.exists('logs'):
    os.makedirs('logs')

# Cấu hình ghi log vào trong folder 'logs'
logging.basicConfig(
    filename='logs/roster_app.log',  # Đã thêm đường dẫn folder ở phía trước
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# dữ liệu đội hình gốc
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched" 
    }
]

def calculate_actual_pay(player_dict):
    """tính lương thực nhận dựa trên trạng thái"""
    try:
        if player_dict["status"] == "Active":
            return player_dict["salary"]
        elif player_dict["status"] == "Benched":
            return player_dict["salary"] * 0.5
        else:
            return 0.0
    except KeyError:
        return 0.0

def display_roster(roster_list):
    """in danh sách đội hình"""
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        logging.info("Coach viewed the team roster. Roster is empty.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID       | Tên tuyển thủ        | Vị trí          | Lương        | Trạng thái")
    print("-" * 80)
    
    # duyệt danh sách in ra màn hình
    for p in roster_list:
        try:
            p_id = p["player_id"].ljust(8)
            
            # nếu dự bị thì in thêm chữ
            if p.get("status") == "Benched":
                name = f'{p["name"]} [DỰ BỊ]'.ljust(20)
            else:
                name = p["name"].ljust(20)
                
            role = p["role"].ljust(15)
            salary = f'{p["salary"]:,.1f}'.ljust(12)
            status = p.get("status", "Unknown")
            
            print(f"{p_id} | {name} | {role} | {salary} | {status}")
        except KeyError as e:
            print(f"Lỗi hiển thị dữ liệu: Thiếu thông tin {e}")
            logging.error(f"Missing key in display_roster: {e}")
            
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    """chức năng 2: thêm tuyển thủ"""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    p_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    for p in roster_list:
        if p["player_id"] == p_id:
            print(f"\nLỗi: Mã tuyển thủ {p_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {p_id}")
            return
            
    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    # bẫy lỗi nhập lương
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
            
    new_player = {
        "player_id": p_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    """chức năng 3: sửa lương hoặc trạng thái"""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    p_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for p in roster_list:
        if p["player_id"] == p_id:
            target_player = p
            break
            
    if target_player is None:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {p_id}.")
        logging.warning(f"Failed to update player - Player ID {p_id} not found")
        return
        
    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {target_player['status']}")
    
    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("\nLương phải là số dương. Vui lòng nhập lại.")
                    continue
                break
            except ValueError:
                print("\nLương phải là số. Vui lòng nhập lại.")
                
        old_salary = target_player["salary"]
        target_player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {p_id}.")
        logging.info(f"Updated player {p_id} salary from {old_salary} to {new_salary}")
        
    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        st_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        if st_choice == "1":
            target_player["status"] = "Active"
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {p_id}.")
            logging.info(f"Updated player {p_id} status to Active")
        elif st_choice == "2":
            target_player["status"] = "Benched"
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {p_id}.")
            logging.info(f"Updated player {p_id} status to Benched")
        else:
            print("\nLựa chọn không hợp lệ. Hủy cập nhật.")
    else:
        print("\nLựa chọn không hợp lệ. Hủy cập nhật.")

def generate_payroll_report(roster_list):
    """chức năng 4: xuất báo cáo tiền lương"""
    if len(roster_list) == 0:
        print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return
        
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    print("ID       | Tên tuyển thủ   | Trạng thái | Lương gốc    | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    
    for p in roster_list:
        try:
            actual_pay = calculate_actual_pay(p)
            total_payroll += actual_pay
            
            p_id = p["player_id"].ljust(8)
            name = p["name"].ljust(15)
            status = p["status"].ljust(10)
            base_salary = f'{p["salary"]:,.1f}'.ljust(12)
            actual_pay_str = f'{actual_pay:,.1f}'
            
            print(f"{p_id} | {name} | {status} | {base_salary} | {actual_pay_str}")
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {e}")
            
    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main():
    """hàm gọi giao diện người dùng"""
    menu = """
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ===== 
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
================================================== 
"""
    while True:
        print(menu)
        try:
            select = int(input("Chọn chức năng (1-5): "))
            
            if select == 1:
                display_roster(roster)
            elif select == 2:
                sign_player(roster)
            elif select == 3:
                update_player_status(roster)
            elif select == 4:
                generate_payroll_report(roster)
            elif select == 5:
                print("\nThoát hệ thống thành công!")
                logging.info("System closed and program exited.")
                break
            else:
                print("\nVui lòng chọn đúng chức năng (1-5).")
                
        except ValueError:
            print("\nLỗi: Bạn cần nhập số! Yêu cầu nhập lại!")

# class kiểm thử unit test theo yêu cầu đề bài
class TestRosterLogic(unittest.TestCase):
    
    def test_active_player_pay(self):
        player = {
            "player_id": "T01",
            "name": "Test1",
            "role": "Mid",
            "salary": 1000.0,
            "status": "Active"
        }
        self.assertEqual(calculate_actual_pay(player), 1000.0)
        
    def test_benched_player_pay(self):
        player = {
            "player_id": "T02",
            "name": "Test2",
            "role": "Top",
            "salary": 1000.0,
            "status": "Benched"
        }
        self.assertEqual(calculate_actual_pay(player), 500.0)

# điểm bắt đầu kích hoạt chạy code
if __name__ == "__main__":
    main()
    