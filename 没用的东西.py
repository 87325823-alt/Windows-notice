import tkinter as tk
import threading
import time
import os

def create_vbs_notification(title, message):
    """创建VBScript文件来显示通知"""
    vbs_code = f'''
    Set objShell = CreateObject("WScript.Shell")
    
    ' 创建弹出式通知
    strMessage = "{message}"
    strTitle = "{title}"
    
    ' 使用Popup方法显示通知（会在屏幕中央显示）
    intType = 64 ' vbInformation
    objShell.Popup strMessage, 5, strTitle, intType
    
    ' 或者使用msgbox（更可靠）
    ' MsgBox strMessage, vbInformation, strTitle
    '''
    
    # 保存为临时文件
    temp_file = "temp_notify.vbs"
    with open(temp_file, "w", encoding="gbk") as f:
        f.write(vbs_code)
    
    return temp_file

def show_vbs_notification(title, message):
    """使用VBScript显示通知"""
    try:
        # 创建VBS文件
        vbs_file = create_vbs_notification(title, message)
        
        # 执行VBS文件
        os.system(f'start wscript "{vbs_file}"')
        
        # 延迟后删除临时文件
        def cleanup():
            time.sleep(6)
            try:
                os.remove(vbs_file)
            except:
                pass
        
        threading.Thread(target=cleanup, daemon=True).start()
        return True
    except Exception as e:
        print(f"VBS通知失败: {e}")
        return False

def show_custom_toast(title, message):
    """使用Tkinter创建自定义右下角通知"""
    try:
        # 创建新窗口作为通知
        toast = tk.Toplevel()
        toast.title(title)
        
        # 设置窗口属性（无边框，总在最前）
        toast.overrideredirect(True)
        toast.attributes('-topmost', True)
        
        # 设置窗口大小和位置（右下角）
        toast_width = 300
        toast_height = 120
        
        screen_width = toast.winfo_screenwidth()
        screen_height = toast.winfo_screenheight()
        
        x = screen_width - toast_width - 20
        y = screen_height - toast_height - 60
        
        toast.geometry(f'{toast_width}x{toast_height}+{x}+{y}')
        
        # 设置窗口样式
        toast.configure(bg='#333333')
        
        # 标题
        title_label = tk.Label(
            toast,
            text=title,
            font=("Arial", 11, "bold"),
            bg='#444444',
            fg='white',
            anchor='w'
        )
        title_label.pack(fill='x', padx=10, pady=(10, 5))
        
        # 消息内容
        message_label = tk.Label(
            toast,
            text=message,
            font=("Arial", 10),
            bg='#333333',
            fg='white',
            wraplength=280,
            justify='left'
        )
        message_label.pack(fill='both', expand=True, padx=10, pady=5)
        
        # 关闭按钮
        def close_toast():
            toast.destroy()
        
        close_btn = tk.Button(
            toast,
            text="关闭",
            command=close_toast,
            font=("Arial", 9),
            bg='#555555',
            fg='white',
            relief='flat'
        )
        close_btn.pack(pady=(0, 10))
        
        # 5秒后自动关闭
        toast.after(5000, close_toast)
        
        # 显示窗口
        toast.deiconify()
        
        # 添加淡入效果
        alpha = 0.0
        def fade_in():
            nonlocal alpha
            if alpha < 1.0:
                alpha += 0.1
                toast.attributes('-alpha', alpha)
                toast.after(50, fade_in)
        
        toast.attributes('-alpha', 0.0)
        fade_in()
        
        return True
    except Exception as e:
        print(f"自定义通知失败: {e}")
        return False

# 主程序
class NotificationApp:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_ui()
        
    def setup_ui(self):
        self.root.title("右下角通知工具")
        self.root.geometry("400x400")
        
        # 标题
        title_frame = tk.Frame(self.root)
        title_frame.pack(pady=20)
        
        tk.Label(
            title_frame,
            text="💬 右下角通知工具",
            font=("微软雅黑", 16)
        ).pack()
        
        # 分隔线
        tk.Frame(self.root, height=2, bg="#CCCCCC").pack(fill='x', padx=20)
        
        # 输入区域
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=20, padx=20)
        
        # 主标题
        tk.Label(
            input_frame,
            text="主标题:",
            font=("微软雅黑", 11)
        ).grid(row=0, column=0, sticky='w', pady=(0, 5))
        
        self.title_entry = tk.Entry(
            input_frame,
            width=30,
            font=("微软雅黑", 10)
        )
        self.title_entry.grid(row=0, column=1, pady=(0, 5), padx=(10, 0))
        self.title_entry.insert(0, "重要通知")
        
        # 消息内容
        tk.Label(
            input_frame,
            text="消息内容:",
            font=("微软雅黑", 11)
        ).grid(row=1, column=0, sticky='nw', pady=(10, 5))
        
        self.message_text = tk.Text(
            input_frame,
            width=30,
            height=8,
            font=("微软雅黑", 10)
        )
        self.message_text.grid(row=1, column=1, pady=(10, 5), padx=(10, 0))
        self.message_text.insert("1.0", "请输入通知内容...")
        
        # 按钮区域
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)
        
        # 发送按钮 - 使用自定义右下角通知
        tk.Button(
            button_frame,
            text="发送右下角通知",
            command=self.send_custom_toast,
            bg="#4CAF50",
            fg="white",
            font=("微软雅黑", 11),
            width=15,
            height=1
        ).pack(side=tk.LEFT, padx=5)
        
        # 测试按钮
        tk.Button(
            button_frame,
            text="测试通知",
            command=self.test_notification,
            bg="#2196F3",
            fg="white",
            font=("微软雅黑", 11),
            width=10,
            height=1
        ).pack(side=tk.LEFT, padx=5)
        
        # 状态标签
        self.status_label = tk.Label(
            self.root,
            text="就绪",
            font=("微软雅黑", 9)
        )
        self.status_label.pack(pady=10)
        
        # 绑定回车键
        self.root.bind('<Return>', lambda e: self.send_custom_toast())
        
    def send_custom_toast(self):
        """发送自定义右下角通知"""
        title = self.title_entry.get().strip()
        message = self.message_text.get("1.0", "end-1c").strip()
        
        if not title:
            title = "通知"
        
        if not message:
            self.status_label.config(text="请输入消息内容", fg="red")
            return
        
        self.status_label.config(text="正在显示通知...", fg="blue")
        
        def send():
            if show_custom_toast(title, message):
                self.status_label.config(text="✓ 通知已显示在右下角", fg="green")
            else:
                # 如果自定义通知失败，使用VBScript
                if show_vbs_notification(title, message):
                    self.status_label.config(text="✓ 通知已显示", fg="green")
                else:
                    self.status_label.config(text="✗ 显示失败", fg="red")
            
            # 3秒后恢复状态
            self.root.after(3000, lambda: self.status_label.config(text="就绪", fg="black"))
        
        threading.Thread(target=send, daemon=True).start()
    
    def test_notification(self):
        """发送测试通知"""
        import datetime
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, "测试通知")
        
        self.message_text.delete("1.0", tk.END)
        self.message_text.insert("1.0", 
            f"✅ 测试通知\n"
            f"时间：{current_time}\n"
            f"这是一个测试右下角通知\n"
            f"会在屏幕右下角显示5秒后自动消失"
        )
        
        self.send_custom_toast()
    
    def run(self):
        self.root.mainloop()

# 运行程序
if __name__ == "__main__":
    print("启动右下角通知工具...")
    app = NotificationApp()
    app.run()
