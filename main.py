#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
软件保活工具主程序
一个简单易用的软件保活工具，可以监控指定的应用程序，当应用程序意外退出时自动重新启动。
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """检查依赖库是否安装"""
    try:
        import psutil
        return True
    except ImportError:
        return False

def install_dependencies():
    """安装依赖库"""
    try:
        import subprocess
        import sys
        
        # 尝试安装psutil
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'psutil==5.9.5'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            return True
        else:
            print(f"安装失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"安装依赖库时出错: {e}")
        return False

def main():
    """主函数"""
    # 检查依赖库
    if not check_dependencies():
        # 创建一个简单的对话框询问是否安装依赖
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        
        result = messagebox.askyesno(
            "缺少依赖库", 
            "程序需要 psutil 库才能运行。\n\n是否现在自动安装？\n\n点击'是'将自动安装依赖库\n点击'否'将退出程序"
        )
        
        if result:
            messagebox.showinfo("安装中", "正在安装依赖库，请稍候...")
            if install_dependencies():
                messagebox.showinfo("安装成功", "依赖库安装成功！程序将重新启动。")
                root.destroy()
                # 重新启动程序
                os.execv(sys.executable, [sys.executable] + sys.argv)
            else:
                messagebox.showerror("安装失败", "依赖库安装失败！\n\n请手动运行以下命令安装：\npip install psutil==5.9.5")
                root.destroy()
                return
        else:
            root.destroy()
            return
    
    try:
        # 导入并运行主窗口
        from gui.main_window import MainWindow
        from utils.logger import logger
        
        logger.info("软件保活工具启动")
        
        # 创建并运行主窗口
        app = MainWindow()
        app.run()
        
        logger.info("软件保活工具退出")
        
    except ImportError as e:
        error_msg = f"导入模块失败: {e}\n\n请确保所有文件都在正确的位置。"
        print(error_msg)
        
        # 尝试显示错误对话框
        try:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("导入错误", error_msg)
            root.destroy()
        except:
            pass
            
    except Exception as e:
        error_msg = f"程序运行出错: {e}"
        print(error_msg)
        
        # 尝试显示错误对话框
        try:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("运行错误", error_msg)
            root.destroy()
        except:
            pass

if __name__ == "__main__":
    main()
