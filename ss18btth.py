students = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0,
        "avg": 8.17,
        "rank": "Giỏi"
    }
]

def calculate_avg(math, physics, chemistry):
    return round((math + physics + chemistry) / 3, 2)


def classify(avg):
    if avg < 5:
        return "Yếu"
    elif avg < 7:
        return "Trung bình"
    elif avg < 8:
        return "Khá"
    else:
        return "Giỏi"
    
def show_students(students):
    if not students:
        print("Danh sách sinh viên trống!")
        return

    print(f"{'ID':<10} {'NAME':<20} {'MATH':<10} {'PHYSICS':<10} {'CHEMISTRY':<10} {'AVG':<10} {'RANK':<15}")

    for student in students:
        print(
            f"{student['id']:<10} "
            f"{student['name']:<20} "
            f"{student['math']:<10} "
            f"{student['physics']:<10} "
            f"{student['chemistry']:<10} "
            f"{student['avg']:<10} "
            f"{student['rank']:<15}"
        )

def add_student(students):
    input_id = input("Nhập ID: ")
    input_name = input("Nhập tên: ")
    input_math = float(input("Nhập điểm Toán: "))
    input_physics = float(input("Nhập điểm Lý: "))
    input_chemistry = float(input("Nhập điểm Hóa: "))
    avg = calculate_avg(
        input_math,
        input_physics,
        input_chemistry
    )
    rank = classify(avg)
    students.append({
        "id": input_id,
        "name": input_name,
        "math": input_math,
        "physics": input_physics,
        "chemistry": input_chemistry,
        "avg": avg,
        "rank": rank
    })

    print("Thêm sinh viên thành công!")

def update_student(students):
    input_id = input("Nhập id sinh viên cần cập nhật: ")
    for student in students:
        if input_id != student["id"]:
            print("id không tồn tại")
        else:
            input_math = float(input("Nhập điểm toán sinh viên: "))
            input_phys = float(input("Nhập điểm lý sinh viên: "))
            input_chem = float(input("Nhập điểm hóa sinh viên: "))
            student["math"] = input_math
            student["physics"] = input_phys
            student["chemistry"] = input_chem
            print("Cập nhật sinh viên thành công.")

    

while True:
    choice = input(print('''
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát 
    nhập lựa chọn của bạn '''))
    
    match choice:
        case '1':
            show_students(students)
        case '2':
            add_student(students)
        case '3':
            update_student(students)
        case '8':
            print("thoát ")
            break
        case _:
            print("lựa chọn không hợp lệ ")
