import csv
import matplotlib.pyplot as plt

#tao luu file
FILE = "data_cauthu.csv"

# ttính điểm thống kê danh hiệu
def tinh_diem(ban_thang,kien_tao):
    #Tự động tính: 
    #diem_thanh_tich = (ban_thang * 2) + kien_tao
    return (ban_thang*2) + kien_tao

#xếp hạng
def xep_danh_hieu(diem):
    #danh_hieu: Điểm > 40: "Vàng", > 20: "Bạc", còn lại: "Đồng"
    if diem > 40: 
        return "Vàng"
    elif diem > 20:
        return "Bạc"
    else: 
        return "Đồng"

#load data
def load_data():
    ds = []
    try:
        with open(FILE, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["so_tran"] = int(row["so_tran"])
                row["ban_thang"] = int(row["ban_thang"])
                row["kien_tao"] = int(row["kien_tao"])
                row["diem_thanh_tich"] = int(row["diem_thanh_tich"])
                ds.append(row)
    except FileNotFoundError:
        pass
    return ds

#luu data
def save_data(ds):
     with open(FILE, mode='w', encoding='utf-8', newline='') as f:
        fieldnames = ["ma_ct", "ten_ct", "so_tran", "ban_thang", "kien_tao", "diem_thanh_tich", "danh_hieu"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(ds)


# hiển thị danh sách các cầu thủ
def show(ds):
    print("\n DANH SÁCH CẦU THỦ ")
    if not ds:
        #neu ds trống => in ds trong, dưng 
        print("Danh sách trống!")
        return
    print(f"{'Mã':<10}{'Tên cầu thủ':<20}{'Số trận':<10}{'bàn thắng':<10}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu'}")
    print("-" * 70)
    for c in ds:
        print(f"{c['ma_ct']:<10}{c['ten_ct']:<20}{c['so_tran']:<10}{c['ban_thang']:<10}"
              f"{c['kien_tao']:<10}{c['diem_thanh_tich']:<10}{c['danh_hieu']}")

    
# tthêm cầu thủ mới
def add(ds):
    print("\n THÊM CẦU THỦ ")
    ma = input("Mã cầu thủ: ").upper()
    # ma cau thu khong duoc trung, trung báo tồn tại
    for c in ds:
        if c["ma_ct"] == ma:
            print("Mã cầu thủ đã tồn tại!")
            return

    ten = input("Tên cầu thủ: ")
    try:
        so_tran = int(input("Số trận: "))
        ban = int(input("Bàn thắng: "))
        kt = int(input("Kiến tạo: "))
        if so_tran < 0 or ban < 0 or kt < 0:
            print("Chỉ số phải >= 0")
            return
    except:
        print("Vui lòng nhập số!")
        return

    diem = tinh_diem(ban, kt)
    danh_hieu = xep_danh_hieu(diem)
    #them vào cuối danh sách(append)
    ds.append({
        "ma_ct": ma,
        "ten_ct": ten,
        "so_tran": so_tran,
        "ban_thang": ban,
        "kien_tao": kt,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    })
    #thông báo thêm thành công
    print("Thêm thành công!")


#cap nhat, ssswar thông tin cầu thủ
def update(ds):
    #nhap mã cầu thủ cần sửa thông tin
    ma = input("\nNhập mã cầu thủ cần sửa: ").upper()
    for c in ds:
        if c["ma_ct"] == ma:
            #tim thay => sua tt
            print(" Tìm thấy:", c["ten_ct"])
            try:
                ban = int(input("Bàn thắng mới: "))
                kt = int(input("Kiến tạo mới: "))
            except:
                print("Phải nhập số!")
                return

            c["ban_thang"] = ban
            c["kien_tao"] = kt
            c["diem_thanh_tich"] = tinh_diem(ban, kt)
            c["danh_hieu"] = xep_danh_hieu(c["diem_thanh_tich"])
            #ththông báo cập nhật thành công
            print("Cập nhật thành công!")
            return
    #ththông báo không tìm thấy
    print(" Không tìm thấy mã cầu thủ!")

#xóa cầu thủ khỏi danh sách
def delete(ds):
    ma = input("\nNhập mã cầu thủ cần xóa: ").upper()
    for c in ds:
        if c["ma_ct"] == ma:
            xn = input("Bạn chắc muốn xóa? (y/n): ")
            if xn.lower() == "y":
                ds.remove(c)
                #thông báo xóa thành công
                print(" Xóa thành công!")
            return
    #thông báo không tìm thấy cầu thủ
    print("Không tìm thấy!")
    

#tìm kiếm cầu thủ trong danh sách

def search(ds):
    #tìm keiems theo tên
    key = input("\nNhập tên hoặc mã cầu thủ: ").lower()
    rs = [c for c in ds if key in c["ten_ct"].lower() or key == c["ma_ct"].lower()]
    if rs:
        #tim thay => in ra
        show(rs)
    else:
        #thong báo không tìm thấy(không tồn tại)
        print(" Không tìm thấy!")


#sắp xếp danh sách cầu thủ

def soft(ds):
    #sắp xếp theo diểm thành tích
    print("\n1. Theo điểm thành tích ↓")
    #sắp xep theo so abfn thắng
    print("2. Theo bàn thắng ↓")
    chon = input("Chọn: ")
    if chon == "1":
        ds.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
    elif chon == "2":
        ds.sort(key=lambda x: x["ban_thang"], reverse=True)
    #thông báo sắp xếp thành cồng
    print("Sắp xếp thành công!")



# thông kê cầu thủ theo danh hiệu
def statistics(ds):
    dem = {"Vàng": 0, "Bạc": 0, "Đồng": 0}
    for c in ds:
        dem[c["danh_hieu"]] += 1
    print("\nTHỐNG KÊ")
    print(dem)
    return dem


# vẽ biểu đồ thống kê số lượng cầu thủ theo danh hiệu
def draw(ds):
    dem = statistics(ds)
    plt.pie(dem.values(), labels=dem.keys(), autopct="%1.1f%%")
    #tên biểu dodof
    plt.title("Biểu đồ danh hiệu cầu thủ")
    plt.show()
    
    
#menu nguoi dung

def menu():
    #load du liệu
    ds = load_data()
    while True:
        print("\n MENU QUẢN LÝ CẦU THỦ BÓNG ĐÁ ")
        print("1. Hiển thị danh sách")
        print("2. Thêm cầu thủ")
        print("3. Cập nhật cầu thủ")
        print("4. Xoá cầu thủ")
        print("5. Tìm kiếm")
        print("6. Sắp xếp")
        print("7. Thống kê")
        print("8. Vẽ biểu đồ")
        print("9. Lưu file CSV")
        print("10. Thoát")

        #nhap vao lựa chọn 1- 10
        chon = input("lựa chọn của bạn(1-10): ")

        if chon == "1": 
            show(ds)
        elif chon == "2": 
            add(ds)
        elif chon == "3": 
            update(ds)
        elif chon == "4": 
            delete(ds)
        elif chon == "5": 
            search(ds)
        elif chon == "6": 
            soft(ds)
        elif chon == "7": 
            statistics(ds)
        elif chon == "8": 
            draw(ds)
        elif chon == "9":
            save_data(ds)
            #sau khi lưu => thôg báo
            print(" Đã lưu CSV!")
        elif chon == "10":
            save_data(ds)
            #thong bao khi chọn 10 => thoát chương trình, thoát khỏi vòng lặp while
            print(" Thoát chương trình...")
            break
        else:
            print("Lựa chọn của bạn không hợp lệ. Vui lòng nhập lại!")

menu()
    