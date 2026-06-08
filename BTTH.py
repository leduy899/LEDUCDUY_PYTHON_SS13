parking_lot = [{
            'id': 1,
            'type': 'xe may',
            'owner': 'nguyen van a'
        }]
id = 1
while True:
    print("""
============================================
        QUẢN LÝ BAI XE - SMART PARKING
============================================
1. Thêm xe mới vào bãi
2. Hien thị danh sach xe trong bai
3. Tìm kiêm xe theo mã (id)
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoát chương trình
============================================
""")
    
    choice = input("Chon chuc nang tu 1 den 5: ").strip()
    if choice == "1":
        while True:
            vehicle_type = input("Nhap vao loai xe: ").strip()
            if not vehicle_type:
                print("Loai xe khong duoc de trong!")
                continue
            else:
                break
        
        while True:
            car_owner = input("Nhap vao ten chu xe: ").strip()
            if not car_owner:
                print("Chu xe khong duoc de trong!")
                continue
            else: 
                break
        
        car_new = {
            'id': id,
            'type': vehicle_type,
            'owner': car_owner
        }
        parking_lot.append(car_owner)
        print("Them xe thanh cong")
        id += 1
    
    elif choice == "2":
        if parking_lot == []:
            print("Bãi xe hiện đang trống!")
            continue
        
        print(f"{'ID':<5} | {'Loai xe':<10} | {'Chu xe'}")
        print("-" * 30)
        for car in parking_lot:
            print(f"{car['id']:<5} | {car['type']:<10} | {car['owner']}")

    elif choice == "3":
        id_input = input("Nhap ID xe can tim: ").strip()
        id_input = int(id_input)
        check = False
        for car in parking_lot:
            if car["id"] == id_input:
                check = True
                break
        if not check:
            print(f"Không tìm thấy xe có ID {[id_input]}!")
        else:
            print(parking_lot)

    elif choice == "4":
        id_input = input("Nhap vao id can xoa: ").strip()

        if not id_input.isdigit():
            print("Vui long nhap so !")
            continue

        id_delete = int(id_input)
        is_found = None
        for i in range(len(parking_lot)):
            if parking_lot[i]["id"] == id_delete:
                is_found=i
                break
        if  is_found == None:
            print(f"Không tìm thấy xe có ID {id_delete}!")
        else:
           del parking_lot[is_found]
           print(f"Da xoa thanh cong xe co id: {id_delete}")

    elif choice == "5":
        print("Good Bye!!!")
        break
    else:
        print("Lua chon khong hop le vui long chon tu 1 den 5")
