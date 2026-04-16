import customtkinter as ctk
from tkinter import messagebox
import os
import sqlite3
import shutil
import time

ctk.set_appearance_mode("Dark")

class HaNoKiFTool(ctk.CTk):
    def __init__(self):
        super().__init__()
        # Đã sửa tên tool theo yêu cầu
        self.title("tool loc file vip pro made by haizaadi3")
        self.geometry("650x500")

        # UI Header
        ctk.CTkLabel(self, text="tool loc file vip pro", font=("Arial", 24, "bold"), text_color="#3498db").pack(pady=10)
        ctk.CTkLabel(self, text="made by haizaadi3", font=("Arial", 13, "italic"), text_color="cyan").pack()

        # Input
        self.key_input = ctk.CTkEntry(self, placeholder_text="Nhập từ khóa cần quét từ Chrome...", width=450, height=35)
        self.key_input.pack(pady=20)

        # Button
        self.btn = ctk.CTkButton(self, text="QUÉT VÀ TỰ CHỈ LỖI", fg_color="#2ecc71", hover_color="#27ae60",
                                 height=45, font=("Arial", 14, "bold"), command=self.scan_with_debug)
        self.btn.pack(pady=10)

        # Khu vực hiển thị lỗi/trạng thái
        self.log_box = ctk.CTkTextbox(self, width=550, height=150, font=("Consolas", 12))
        self.log_box.pack(pady=20, padx=20)
        self.log_box.insert("0.0", "Hệ thống: Sẵn sàng...\nChờ lệnh từ haizaadi3...")

    def log(self, message):
        self.log_box.insert("end", f"\n>> {message}")
        self.log_box.see("end")

    def analyze_error(self, e):
        err_msg = str(e)
        if "Permission denied" in err_msg:
            return "LỖI: Quyền truy cập bị từ chối!\nCÁCH SỬA: Hãy tắt file .txt đang mở hoặc chạy Tool bằng quyền Admin."
        elif "no such table" in err_msg:
            return "LỖI: Cấu trúc Chrome đã thay đổi!\nCÁCH SỬA: Cập nhật Chrome hoặc liên hệ haizaadi3 để sửa code."
        elif "database is locked" in err_msg:
            return "LỖI: File dữ liệu đang bị khóa!\nCÁCH SỬA: Hãy đóng trình duyệt Chrome hoàn toàn rồi thử lại."
        elif "FileNotFoundError" in err_msg:
            return "LỖI: Không tìm thấy Chrome!\nCÁCH SỬA: Kiểm tra xem bạn có cài Chrome ở ổ C không?"
        else:
            return f"LỖI LẠ: {err_msg}\nCÁCH SỬA: Copy mã lỗi này gửi cho mình nhé!"

    def scan_with_debug(self):
        keyword = self.key_input.get().lower()
        if not keyword:
            messagebox.showwarning("Nhắc nhở", "Bạn chưa nhập từ khóa!")
            return

        self.log_box.delete("0.0", "end")
        self.log("Bắt đầu quét dữ liệu...")
        
        user_path = os.path.expanduser('~')
        history_path = os.path.join(user_path, "AppData", "Local", "Google", "Chrome", "User Data", "Default", "History")
        temp_db = "debug_chrome.db"

        try:
            if not os.path.exists(history_path):
                raise FileNotFoundError("Không tìm thấy đường dẫn History Chrome.")

            self.log("Đang copy dữ liệu Chrome để tránh bị khóa...")
            shutil.copyfile(history_path, temp_db)

            self.log("Đang truy cập Database...")
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            
            cursor.execute("SELECT title, url FROM urls")
            rows = cursor.fetchall()
            
            self.log(f"Đang lọc từ khóa: '{keyword}'...")
            results = [f"{r[0]} | {r[1]}" for r in rows if keyword in str(r[0]).lower() or keyword in str(r[1]).lower()]

            conn.close()
            if os.path.exists(temp_db): os.remove(temp_db)

            if results:
                filename = f"kq_{int(time.time())}.txt"
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(f"TOOL LOC FILE VIP PRO\nMADE BY HAIZAADI3\nKEYWORD: {keyword}\n\n")
                    f.write("\n".join(results))
                
                self.log(f"THÀNH CÔNG! Tìm thấy {len(results)} dòng.")
                self.log(f"File: {filename}")
                os.startfile(os.getcwd())
                messagebox.showinfo("Xong", "Đã quét xong!")
            else:
                self.log("Không tìm thấy từ khóa nào phù hợp.")

        except Exception as e:
            huong_dan = self.analyze_error(e)
            self.log("-" * 30)
            self.log(huong_dan)
            messagebox.showerror("Phát hiện lỗi", huong_dan)
            if os.path.exists(temp_db): os.remove(temp_db)

if __name__ == "__main__":
    app = HaNoKiFTool()
    app.mainloop()