parking = [
    {
        'id': 1,
        'type': 'Xe may',
        'owner': 'Nguyen Van A'
    },
    {
        'id': 2,
        'type': 'O to',
        'owner': 'Tran Van B'
    }
]
id_counter = 3

while True:
    print("""\n       QUẢN LÝ BÃI XE - SMART PARKING
    1. Thêm xe mới vào bãi
    2. Hiển thị danh sách xe trong bãi
    3. Tìm kiếm xe theo mã (id)
    4. Xóa xe khỏi bãi (khi xe ra)
    5. Thoát chương trình """)

    choice = input("Nhập lựa chọn:")
    
    if choice == '1':
        id = id_counter
        
        type = input("Nhập loại xe: ").strip()
        if type == "":
            print("Loại xe không được để trống!")
            continue
        
        owner = input("Nhập chủ xe: ").strip()
        if owner == "":
            print("Tên chủ xe không được để trống!")
            continue
        
        parking.append({"id": id, "type": type, "owner": owner})
        id_counter += 1
        
        
    elif choice == "2":
        if not parking:
            print("Bãi xe hiện đang trống!")
        else :
            print("ID | Loại Xe | Chủ xe")
            print('-------------------------')
            for car in parking:
                print(f"{car['id']} | {car['type']} | {car['owner']}")
                
    elif choice == "3":
        status = False
        raw_id = input('Nhập id cần tìm: ')
        
        for car in parking:
            if car['id'] == int(raw_id):
                print(f"{car['id']} | {car['type']} | {car['owner']}")
                status = True
                break
            
        if status == False:
            print(f'Không tìm thấy xe có ID {raw_id}!')
                
    elif choice == "4":
        status = False
        raw_id = input('Nhập id cần tìm: ').strip()
        
        for i, car in enumerate(parking):
            if car['id'] == int(raw_id):
                parking.pop(i)
                print(f'Đã xóa xe ID {raw_id} thành công!')
                status = True
                break
        
        if status == False:
            print('Không tìm thấy xe để xóa!')
                 
    else:
        print("Lựa chọn không hợp lệ")
                