inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    
    global inventory_stock
    inventory_stock = inventory_stock + amount
    print("Đã nhập thành công", amount, "sản phẩm.")
    print("Tồn kho hiện tại:", inventory_stock)

def calculate_final_price(quantity, price):
    
    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    
    print("-> Hóa đơn chi tiết:")
    print(f"{'Số lượng':<10}: {quantity} | {'Đơn giá':<8}: ${price:.1f}")
    print(f"{'Tạm tính':<10}: ${subtotal:.1f}")
    print(f"{'Giảm giá (10%)':<14}: ${discount:.1f}")
    print(f"{'Thuế VAT (8%)':<13}: ${vat:.1f}")
    print(f"{'Tổng thanh toán':<15}: ${final_total:.1f}")
    
    return final_total

def process_sale(quantity, price):
    global inventory_stock
    global total_revenue
    
    if quantity > inventory_stock:
        print("Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn", inventory_stock)
        return
        
    final_bill = calculate_final_price(quantity, price)
    inventory_stock = inventory_stock - quantity
    total_revenue = total_revenue + final_bill
    print("Đã bán thành công!")

def print_report():
    """
    In ra bao cao tong quan doanh thu va ton kho toan cuc.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print("Tồn kho hiện tại:", inventory_stock, "sản phẩm")
    print("Tổng doanh thu: $", total_revenue)

while True:
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng (Tính toán hóa đơn)")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    match choice:
        case "1":
            print("--- NHẬP HÀNG ---")
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount > 0:
                    add_stock(amount)
                else:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
            except ValueError:
                print("Lỗi: Bạn phải nhập vào một số nguyên hợp lệ!")
                
        case "2":
            print("--- BÁN HÀNG ---")
            try:
                qty = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                if qty > 0 and price > 0:
                    process_sale(qty, price)
                else:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
            except ValueError:
                print("Lỗi: Số lượng hoặc đơn giá nhập vào không đúng định dạng số!")
                
        case "3":
            print_report()
            
        case "4":
            print("Hệ thống đóng cửa. Tạm biệt Đạt!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!")