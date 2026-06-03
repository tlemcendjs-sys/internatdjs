import tkinter as tk
from tkinter import messagebox, scrolledtext
import webbrowser
import urllib.parse
import pyperclip
import re

class QueueHelperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("مساعد تطبيق دَوْرك")
        self.root.geometry("500x400")
        
        # Configure grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        
        # Title
        title_label = tk.Label(root, text="مساعد تطبيق دَوْرك 🎯", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, pady=10)
        
        # Info text
        info_label = tk.Label(root, text="يمكنك استخدامه لفتح واتساب مباشرة مع الرسالة!", font=("Arial", 10))
        info_label.grid(row=1, column=0, pady=5)
        
        # Phone input
        phone_frame = tk.Frame(root)
        phone_frame.grid(row=2, column=0, pady=5, padx=10, sticky="ew")
        phone_frame.columnconfigure(1, weight=1)
        
        tk.Label(phone_frame, text="📱 رقم الهاتف:", font=("Arial", 11)).grid(row=0, column=0, sticky="e", padx=5)
        self.phone_entry = tk.Entry(phone_frame, font=("Arial", 11))
        self.phone_entry.grid(row=0, column=1, sticky="ew", padx=5)
        self.phone_entry.insert(0, "966")
        
        # Message input
        msg_frame = tk.Frame(root)
        msg_frame.grid(row=3, column=0, pady=5, padx=10, sticky="nsew")
        msg_frame.columnconfigure(0, weight=1)
        msg_frame.rowconfigure(1, weight=1)
        
        tk.Label(msg_frame, text="📝 الرسالة:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", padx=5)
        self.message_text = scrolledtext.ScrolledText(msg_frame, font=("Arial", 10), height=6)
        self.message_text.grid(row=1, column=0, sticky="nsew", padx=5)
        
        # Buttons frame
        buttons_frame = tk.Frame(root)
        buttons_frame.grid(row=4, column=0, pady=15)
        
        send_whatsapp_btn = tk.Button(buttons_frame, text="🟢 فتح واتساب", 
                                      command=self.open_whatsapp,
                                      font=("Arial", 11, "bold"), 
                                      bg="#25D366", fg="white", padx=20, pady=8)
        send_whatsapp_btn.grid(row=0, column=0, padx=5)
        
        paste_btn = tk.Button(buttons_frame, text="📋 لصق من الحافظة", 
                              command=self.paste_from_clipboard,
                              font=("Arial", 11), 
                              bg="#3498DB", fg="white", padx=15, pady=8)
        paste_btn.grid(row=0, column=1, padx=5)
        
        clear_btn = tk.Button(buttons_frame, text="🧹 مسح", 
                              command=self.clear_fields,
                              font=("Arial", 11), 
                              bg="#E74C3C", fg="white", padx=15, pady=8)
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Instructions
        instructions = tk.Label(root, 
                              text="💡 طريقة الاستخدام:\n1. من تطبيق دَوْرك اضغط على 'نسخ رسالة' أو 'SMS'\n2. اضغط هنا على '📋 لصق من الحافظة'\n3. اضغط على '🟢 فتح واتساب'", 
                              font=("Arial", 9), 
                              fg="#555",
                              justify="center")
        instructions.grid(row=5, column=0, pady=10)
        
        # Configure row weights
        root.rowconfigure(3, weight=1)

    def paste_from_clipboard(self):
        try:
            clipboard_content = pyperclip.paste()
            self.message_text.delete(1.0, tk.END)
            self.message_text.insert(tk.END, clipboard_content)
            
            phone_match = re.search(r'(\d{10,15})', clipboard_content)
            if phone_match:
                phone = phone_match.group(1)
                if not phone.startswith('966') and not phone.startswith('0'):
                    phone = '966' + phone
                self.phone_entry.delete(0, tk.END)
                self.phone_entry.insert(0, phone)
            
            messagebox.showinfo("نجاح", "تم لصق المحتوى من الحافظة!")
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ: {str(e)}")

    def open_whatsapp(self):
        phone = self.phone_entry.get().strip()
        message = self.message_text.get(1.0, tk.END).strip()
        
        if not phone:
            messagebox.showwarning("تحذير", "الرجاء إدخال رقم الهاتف!")
            return
        
        phone = re.sub(r'[^0-9]', '', phone)
        
        if message:
            encoded_msg = urllib.parse.quote(message)
            whatsapp_url = f"https://web.whatsapp.com/send?phone={phone}&text={encoded_msg}"
        else:
            whatsapp_url = f"https://web.whatsapp.com/send?phone={phone}"
        
        webbrowser.open(whatsapp_url)
        
        try:
            pyperclip.copy(message)
        except:
            pass

    def clear_fields(self):
        self.phone_entry.delete(0, tk.END)
        self.phone_entry.insert(0, "966")
        self.message_text.delete(1.0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = QueueHelperApp(root)
    root.mainloop()