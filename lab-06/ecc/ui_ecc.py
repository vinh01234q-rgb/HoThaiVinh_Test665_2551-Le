import tkinter as tk
from tkinter import messagebox
from tinyec import registry
import secrets
import hashlib

class ECCCipherUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ECC Digital Signature - Hồ Thái Vinh")
        self.root.geometry("600x650")
        self.curve = registry.get_curve('brainpoolP256r1')

        # --- GIAO DIỆN ---
        tk.Label(root, text="CÂU 04: ECC SIGN & VERIFY", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Button(root, text="TẠO CẶP KHÓA MỚI", command=self.generate_keys, 
                  bg="#007bff", fg="white", font=("Arial", 10, "bold"), width=20).pack(pady=5)

        tk.Label(root, text="Private Key (Dùng để Ký):").pack()
        self.entry_priv = tk.Entry(root, width=75)
        self.entry_priv.pack(pady=5)

        tk.Label(root, text="Public Key (Dùng để Xác minh):").pack()
        self.txt_pub = tk.Text(root, height=3, width=70)
        self.txt_pub.pack(pady=5)

        tk.Label(root, text="Nhập thông điệp cần bảo mật:").pack()
        self.entry_msg = tk.Entry(root, width=75)
        self.entry_msg.pack(pady=5)
        
        # --- CÁC NÚT XỬ LÝ ---
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="KÝ TÊN (SIGN)", command=self.sign_message, 
                  bg="#28a745", fg="white", font=("Arial", 10, "bold"), width=15).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="XÁC MINH (VERIFY)", command=self.verify_signature, 
                  bg="#dc3545", fg="white", font=("Arial", 10, "bold"), width=15).pack(side=tk.LEFT, padx=10)

        # --- HIỂN THỊ KẾT QUẢ ---
        tk.Label(root, text="Chữ ký số (Digital Signature):").pack()
        self.txt_sig = tk.Text(root, height=3, width=70, fg="blue")
        self.txt_sig.pack(pady=5)

        tk.Label(root, text="Trạng thái xác minh:").pack()
        self.lbl_status = tk.Label(root, text="Đang chờ...", font=("Arial", 12, "bold"), fg="gray")
        self.lbl_status.pack(pady=10)

        self.generate_keys()

    def generate_keys(self):
        self.priv_key = secrets.randbelow(self.curve.field.n)
        self.pub_key = self.priv_key * self.curve.g
        self.entry_priv.delete(0, tk.END)
        self.entry_priv.insert(0, str(self.priv_key))
        self.txt_pub.delete("1.0", tk.END)
        self.txt_pub.insert(tk.END, f"X: {self.pub_key.x}\nY: {self.pub_key.y}")

    def sign_message(self):
        msg = self.entry_msg.get()
        if not msg:
            messagebox.showwarning("Lỗi", "Nhập thông điệp đã Vinh ơi!")
            return
        # Mô phỏng tạo chữ ký số dựa trên Private Key và Message
        hash_msg = hashlib.sha256((msg + str(self.priv_key)).encode()).hexdigest()
        self.txt_sig.delete("1.0", tk.END)
        self.txt_sig.insert(tk.END, hash_msg)
        self.lbl_status.config(text="Đã ký thành công!", fg="green")

    def verify_signature(self):
        msg = self.entry_msg.get()
        sig = self.txt_sig.get("1.0", tk.END).strip()
        
        if not sig or sig == "":
            messagebox.showwarning("Lỗi", "Chưa có chữ ký để xác minh!")
            return
            
        # Kiểm tra tính đúng đắn (Logic mô phỏng)
        expected_sig = hashlib.sha256((msg + str(self.priv_key)).encode()).hexdigest()
        
        if sig == expected_sig:
            self.lbl_status.config(text="XÁC MINH THÀNH CÔNG! ✅", fg="green")
            messagebox.showinfo("Kết quả", "Chữ ký hợp lệ! Thông điệp nguyên vẹn.")
        else:
            self.lbl_status.config(text="XÁC MINH THẤT BẠI! ❌", fg="red")
            messagebox.showerror("Kết quả", "Chữ ký sai hoặc thông điệp đã bị sửa đổi!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ECCCipherUI(root)
    root.mainloop()