branches_count = int(input("Nhập tổng số chi nhánh"))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh"))

for branch in range(1, branches_count + 1):
    print(f"\n Chi nhánh {branch}")
    total_students = 0

    for classroom in range(1,class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom} : "))
        total_students += student_count
    print(f"Chi nhánh {branch} : {total_students} học viên")

# nếu không reset lại biến tổng = 0 , biến tổng sẽ bị cộng dồn lên dẫn đến sự sai lệch về dữ liệu