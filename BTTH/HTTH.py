
i = 4

while True:
    
    print('======= HỆ THỐNG XỬ LÝ THÀNH VIÊN =======')
    print('1. Hiện thị chuỗi dữ liệu gốc: ')
    print('2. Chuẩn hóa họ tên và tính tuổi')
    print('3. Tạo mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('=========================================')

    choice = input('Nhập lựa chọn của bạn (1-4)')


    if choice == '1':
        raw_input = input('NHập dữ liệu gốc: ')
        print('Chuỗi dữ liệu gốc hiện tại:' 
            '',(raw_input))
        
    elif choice == '2':
        name = input('Nhập họ tên: ')
        birt_year = int(input('Nhập năm sinh: '))

        name = " ".join(name.split()).title()
        age = 2026 - birt_year

        print('[Kết quả Chuẩn hóa dữ liệu]')
        print('Họ và tên', name)
        print(f'Tuổi hiện tại {age} tuổi')

    elif choice == '3':

        name = input('Nhập họ tên: ')
        birth_year = input('Nhập năm sinh: ')

        name = " ".join(name.split()).title()

        first_name = name.split()[-1]

        last_two = birth_year[-2:]

        ID = first_name.upper() + last_two

        email = name.lower().replace(" ", ".") + "@gmail.com"

        print("\n===================================")
        print(f"{'THẺ THÀNH VIÊN':^35}")
        print("===================================")
        print(f"{'Họ tên:':<12} {name}")
        print(f"{'Mã ID:':<12} {ID}")
        print(f"{'Email:':<12} {email}")
        print("===================================")


    elif choice == '4':
        print('Đã thoát chương trình')
    else:
        print('Chức năng không hợp lệ')
