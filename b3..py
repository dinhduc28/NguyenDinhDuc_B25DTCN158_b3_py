room_count = int(input("Nhập số lượng phòng học: "))

# Bẫy 1
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:

    for i in range(1, room_count + 1):

        print(f"\n--- Phòng học {i} ---")

        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

       
        print("Sơ đồ chỗ ngồi:")

        for row in range(row_count):
            for seat in range(seat_count):
                print("*", end="")
            print()


#     Phân tích Input / Output
# Input
# room_count: số lượng phòng học (int)
# row_count: số hàng ghế (int)
# seat_count: số ghế mỗi hàng (int)
# Output
# In sơ đồ ghế bằng dấu *
# In thông báo lỗi nếu dữ liệu không hợp lệ
# In thông báo khi phòng quá lớn
# Giải pháp thực hiện
# Dùng if kiểm tra dữ liệu hợp lệ
# Dùng for để lặp qua từng phòng học
# Dùng continue để bỏ qua phòng sai dữ liệu
# Dùng break để dừng chương trình khi phòng quá lớn
# Dùng nested loop để in dấu *