import sys 

parking_lot = []
id_counter = 1 

PRICE_MOTO = 5000 
PRICE_CAR = 15000 



while True:
    print("=========================================================")
    print("         QUẢN LÝ BÃI ĐỖ XE  - SMART PARKing              ")
    print("=========================================================") 
    print("1. Đón xe vào bãi (Check-in)")
    print("2. Báo cáo xe trong bãi (List)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Trả xe và Tính phí (Check-out)")
    print("5. Thoát chương trình")
    print("=========================================================")  
    
    choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if not choice_input:
        print("[Lỗi] Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue 
    
    if choice_input == "1":
        print("\n--- TIẾP NHẬN PHƯƠNG TIỆN (CHECK-IN) ---") 
        
        while True:
            plate = input("Nhập biển số xe (VD: 29A-12345): ").strip().upper() 
            
            if not plate:
                print("[Lỗi]: Biển số xe không được để trống. Vui lòng nhập lại.")
                continue 
            
            is_duplicate = False 
            for vehicle in parking_lot:
                if vehicle['plate'] == plate:
                    is_duplicate = True 
                    break 
            
            if is_duplicate:
                print(f"[Lỗi] ERR-01: Xe với biển số này đã tồn tại trong bãi!")
                continue
            break 
                
        while True:
            type_input = input("Chọn loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if not type_input:
                print("[Lỗi]: Loại xe không được để trống.")
                continue
                
            if type_input != '1' and type_input != '2':
                print("[Lỗi] ERR-02: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                continue
            v_type = int(type_input)
            break 
        
        while True:
            entry_input = input("Nhập giờ vào bãi (Số nguyên từ 0 - 23): ").strip()
            if not entry_input:
                print("[Lỗi]: Giờ vào bãi không được để trống.")
                continue
                
            is_valid_hour = True
            for char in entry_input:
                if char < '0' or char > '9':
                    is_valid_hour = False
                    break
            if not is_valid_hour:
                print("[Lỗi]: Định dạng giờ sai. Vui lòng nhập lại bằng số nguyên.")
                continue
                
            entry_time = int(entry_input)
            if entry_time < 0 or entry_time > 23:
                print("[Lỗi]: Giờ vào phải nằm trong phạm vi từ 0 đến 23 giờ.")
                continue
            break
        new_vehicle = {
            'id': id_counter,
            'plate': plate,
            'type': v_type,
            'entry_time': entry_time,
            'status': 'parked' 
        }
        parking_lot.append(new_vehicle)
        print(f"[Thành công]: Xe [{plate}] (Mã số: {id_counter}) đã được đăng ký vào bãi thành công.")
        id_counter += 1 
    elif choice_input == "2":
        
        print("\n--- BÁO CÁO DANH SÁCH XE HIỆN TẠI TRONG BÃI ---") 
        
        if len(parking_lot) == 0:
            print("[Thông báo]: Hiện tại bãi xe trống không có phương tiện nào [Empty list].")
        else:
            print("-" * 65)
            print(f"{'Mã Số':<8} | {'Biển Số Xe':<18} | {'Loại Xe':<15} | {'Giờ Vào bãi':<12}")
            print("-" * 65) 
            
            for vehicle in parking_lot:
                type_name = "Xe máy" if vehicle['type'] == 1 else "Ô tô"  
                print(f"{vehicle['id']:<8} | {vehicle['plate']:<18} | {type_name:<15} | {str(vehicle['entry_time']) + 'h':<12}")
            print("-" * 65)
            print(f"Tổng số xe đang đỗ tại bãi: {len(parking_lot)} xe.") 
    elif choice_input == "3":
        print("\n--- TÌM KIẾM THÔNG TIN XE ---") 
        
        if len(parking_lot) == 0:
            print("[Lỗi] Bãi xe đang trống rỗng. Không có dữ liệu để thực hiện tìm kiếm.")
            continue
        
        search_plate = input("Nhập chính xác biển số xe cần tìm kiếm: ").strip().upper()
        if not search_plate:
            print("[Lỗi]: Nội dung tìm kiếm không được phép bỏ trống.")
            continue
            
        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle['plate'] == search_plate:
                found_vehicle = vehicle
                break 
        if found_vehicle is not None:
            print("\n[ĐÃ TÌM THẤY PHƯƠNG TIỆN]:")
            print(f" + Mã số định danh : {found_vehicle['id']}")
            print(f" + Biển kiểm soát  : {found_vehicle['plate']}")
            print(f" + Loại phương tiện: {'Xe máy' if found_vehicle['type'] == 1 else 'Ô tô'}")
            print(f" + Thời điểm vào   : {found_vehicle['entry_time']} giờ")
        else:
            print(f"[Lỗi] Không tìm thấy biển số [{search_plate}] trong hệ thống!")
    elif choice_input == "4":
        print("\n--- THỦ TỤC XE XUẤT BÃI (CHECK-OUT) ---")
        
        if len(parking_lot) == 0:
            print("[Lỗi] Bãi xe trống. Không có phương tiện nào để thực hiện xuất bãi.")
            continue
            
        checkout_plate = input("Nhập biển số xe yêu cầu trả bãi: ").strip().upper()
        if not checkout_plate:
            print("[Lỗi]: Trường biển số xuất bãi không được để trống.")
            continue 
        
        target_index = -1
        for i in range (len(parking_lot)):
            if parking_lot[i]['plate'] == checkout_plate:
                target_index = i 
                break 
        
        if target_index == -1:
            print(f"[Lỗi] Không tìm thấy biển số [{checkout_plate}] trong hệ thống!")
            continue
        
        target_vehicle = parking_lot[target_index] 
        
        while True:
            exit_input = input(f"Nhập giờ ra của xe (Xe vào lúc {target_vehicle['entry_time']}h): ").strip()
            if not exit_input:
                print("[Lỗi]: Giờ ra khỏi bãi bắt buộc phải nhập dữ liệu.")
                continue
                
            is_valid_exit = True
            for char in exit_input:
                if char < '0' or char > '9':
                    is_valid_exit = False
                    break
            if not is_valid_exit:
                print("[Lỗi]: Định dạng giờ ra sai. Vui lòng nhập lại bằng ký tự số.")
                continue
                
            exit_time = int(exit_input)
            if exit_time < 0 or exit_time > 23:
                print("[Lỗi]: Giờ ra phải hợp lệ nằm trong phạm vi mốc thời gian từ 0 đến 23 giờ.")
                continue 
            
            if exit_time < target_vehicle['entry_time']:
                print(f"[Lỗi] Giờ ra phải sau hoặc bằng giờ vào!")
                continue
            break 
        
        duration = exit_time - target_vehicle['entry_time'] 
        
        if duration == 0:
            duration = 1 
            
        unit_price = PRICE_MOTO if target_vehicle['type'] == 1 else PRICE_CAR
        total_fee = duration * unit_price 
        
        print("\n" + "*"*35)
        print("      HÓA ĐƠN THANH TOÁN")
        print("*"*35)
        print(f" Biển số xe : {target_vehicle['plate']}")
        print(f" Loại xe    : {'Xe máy' if target_vehicle['type'] == 1 else 'Ô tô'}")
        print(f" Thời gian  : {target_vehicle['entry_time']}h -> {exit_time}h ({duration} tiếng)")
        print(f" Thành tiền : {total_fee:,} VNĐ")
        print("*"*35) 
        
        parking_lot.pop(target_index)
        print(f"[Thành công]: Xe [{checkout_plate}] đã thanh toán và an toàn rời khỏi bãi đỗ xe.") 
        
    elif choice_input == "5":
            print("\n[Hệ thống]: Đang tiến hành đóng cơ sở dữ liệu bãi xe và tắt chương trình.")
            print("Cảm ơn bạn đã sử dụng dịch vụ! Hẹn gặp lại.")
            sys.exit()