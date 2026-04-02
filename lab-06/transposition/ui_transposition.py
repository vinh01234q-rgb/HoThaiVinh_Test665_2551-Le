import tkinter as tk
from tkinter import messagebox
import math

# --- CLASS LOGIC (Giữ nguyên bản của bạn) ---
class TranspositionCipher:
    def encrypt(self, text, key):
        # Tránh lỗi nếu key <= 0
        if key <= 0: return text 
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        if key <= 0: return text
        num_cols = math.ceil(len(text) / key)
        num_rows = key
        num_shaded_boxes = (num_cols * num_rows) - len(text)
        decrypted_text = [''] * num_cols
        row, col = 0, 0
        for symbol in text:
            decrypted_text[col] += symbol
            col += 1
            if col == num_cols or (col == num_cols - 1 and row >= num_rows - num_shaded_boxes):
                col = 0
                row += 1
        return ''.join(decrypted_text)

# --- XỬ LÝ GIAO DIỆN ---
def thuc_hien(mode):
    try:
        # Lấy dữ liệu từ các ô nhập
        key_raw = entry_key.get().strip()
        text = entry_text.get().strip()
        
        if not key_raw or not text:
            messagebox.showwarning("Chú ý", "Bạn chưa nhập đủ Key hoặc Nội dung!")
            return
            
        key = int(key_raw)
        cipher = TranspositionCipher()
        
        if mode == 'encrypt':
            ket_qua = cipher.encrypt(text, key)
            print(f"Đang mã hóa: {text} với Key: {key} -> Kết quả: {ket_qua}")
        else:
            ket_qua = cipher.decrypt(text, key)
            print(f"Đang giải mã: {text} với Key: {key} -> Kết quả: {ket_qua}")
            
        # Hiển thị kết quả lên giao diện
        entry_result.delete(0, tk.END)
        entry_result.insert(0, ket_qua)
        
    except ValueError:
        messagebox.showerror("Lỗi", "Key phải là con số nguyên nhé!")
    except Exception as e:
        messagebox.showerror("Lỗi hệ thống", f"Có lỗi xảy ra: {str(e)}")

# --- TẠO CỬA SỔ UI ---
root = tk.Tk()
root.title("Transposition UI ")
root.geometry("500x380")

tk.Label(root, text="CÂU 03: UI MÃ HÓA HOÁN VỊ", font=("Arial", 14, "bold")).pack(pady=15)

tk.Label(root, text="Nhập văn bản:").pack()
entry_text = tk.Entry(root, width=55)
entry_text.pack(pady=5)

tk.Label(root, text="Nhập Key (Số cột):").pack()
entry_key = tk.Entry(root, width=15)
entry_key.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="MÃ HÓA", command=lambda: thuc_hien('encrypt'), 
          bg="green", fg="white", width=12, font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=10)
tk.Button(btn_frame, text="GIẢI MÃ", command=lambda: thuc_hien('decrypt'), 
          bg="orange", fg="white", width=12, font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=10)

tk.Label(root, text="KẾT QUẢ:").pack()
entry_result = tk.Entry(root, width=55, font=("Arial", 11, "bold"), fg="blue")
entry_result.pack(pady=5)

root.mainloop()