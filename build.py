#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
软件保活工具打包脚本
使用PyInstaller将Python程序打包成单个EXE文件
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def clean_build_files():
    """清理之前的构建文件"""
    print("🧹 清理构建文件...")
    
    # 要清理的目录和文件
    clean_targets = [
        "build",
        "dist", 
        "__pycache__",
        "软件保活工具.spec"
    ]
    
    for target in clean_targets:
        if os.path.exists(target):
            if os.path.isdir(target):
                shutil.rmtree(target)
                print(f"   删除目录: {target}")
            else:
                os.remove(target)
                print(f"   删除文件: {target}")

def check_requirements():
    """检查打包所需的文件"""
    print("📋 检查必需文件...")
    
    required_files = [
        "main.py",
        "icon.ico",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"   ✅ {file}")
    
    if missing_files:
        print(f"❌ 缺少必需文件: {', '.join(missing_files)}")
        return False
    
    return True

def create_version_file():
    """创建版本信息文件"""
    print("📝 创建版本信息文件...")
    
    version_info = """# UTF-8
#
# For more details about fixed file info 'ffi' see:
# http://msdn.microsoft.com/en-us/library/ms646997.aspx
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1,0,0,0),
    prodvers=(1,0,0,0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
    ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'080404B0',
        [StringStruct(u'CompanyName', u'软件保活工具'),
        StringStruct(u'FileDescription', u'一个简单易用的软件保活工具'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'软件保活工具'),
        StringStruct(u'LegalCopyright', u'© 2024 软件保活工具'),
        StringStruct(u'OriginalFilename', u'软件保活工具.exe'),
        StringStruct(u'ProductName', u'软件保活工具'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ]), 
    VarFileInfo([VarStruct(u'Translation', [2052, 1200])])
  ]
)"""
    
    with open("version_info.txt", "w", encoding="utf-8") as f:
        f.write(version_info)
    
    print("   ✅ version_info.txt")

def build_exe():
    """构建EXE文件"""
    print("🔨 开始构建EXE文件...")
    
    # PyInstaller命令参数
    cmd = [
        "pyinstaller",
        "--onefile",                    # 打包成单个文件
        "--windowed",                   # 无控制台窗口
        "--icon=icon.ico",              # 设置图标
        "--name=软件保活工具",           # 设置输出文件名
        "--version-file=version_info.txt",  # 版本信息
        "--add-data=icon.ico;.",        # 包含图标文件
        "--hidden-import=tkinter",      # 确保tkinter被包含
        "--hidden-import=psutil",       # 确保psutil被包含
        "--exclude-module=matplotlib",  # 排除不需要的模块
        "--exclude-module=numpy",       # 排除不需要的模块
        "--exclude-module=pandas",      # 排除不需要的模块
        "--exclude-module=scipy",       # 排除不需要的模块
        "--exclude-module=PIL.ImageQt", # 排除不需要的PIL模块
        "--clean",                      # 清理临时文件
        "main.py"                       # 主程序文件
    ]
    
    print(f"执行命令: {' '.join(cmd)}")
    
    try:
        # 执行PyInstaller命令
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ 构建成功！")
            return True
        else:
            print("❌ 构建失败！")
            print("错误输出:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ 构建过程中出错: {e}")
        return False

def post_build_cleanup():
    """构建后清理"""
    print("🧹 构建后清理...")
    
    # 删除临时文件
    temp_files = [
        "version_info.txt",
        "软件保活工具.spec"
    ]
    
    for file in temp_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"   删除临时文件: {file}")
    
    # 删除build目录
    if os.path.exists("build"):
        shutil.rmtree("build")
        print("   删除build目录")

def check_output():
    """检查输出文件"""
    print("📦 检查输出文件...")
    
    exe_path = os.path.join("dist", "软件保活工具.exe")
    
    if os.path.exists(exe_path):
        file_size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
        print(f"✅ EXE文件已生成: {exe_path}")
        print(f"   文件大小: {file_size:.1f} MB")
        
        # 创建发布目录
        release_dir = "release"
        if not os.path.exists(release_dir):
            os.makedirs(release_dir)
        
        # 复制EXE文件到发布目录
        release_exe = os.path.join(release_dir, "软件保活工具.exe")
        shutil.copy2(exe_path, release_exe)
        print(f"📁 已复制到发布目录: {release_exe}")
        
        # 创建使用说明
        readme_content = """# 软件保活工具 v1.0

## 使用方法

1. 双击运行 "软件保活工具.exe"
2. 点击"添加应用"按钮添加要监控的程序
3. 点击"开始监控"开始保活监控

## 注意事项

- 首次运行可能需要几秒钟启动时间（正常现象）
- 如果杀毒软件报警，请添加到白名单
- 监控需要管理员权限的程序时，请以管理员身份运行本工具

## 技术支持

如有问题，请查看程序目录下的日志文件 app.log
"""
        
        readme_path = os.path.join(release_dir, "使用说明.txt")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(readme_content)
        
        print(f"📄 已创建使用说明: {readme_path}")
        
        return True
    else:
        print("❌ EXE文件未找到！")
        return False

def main():
    """主函数"""
    print("🚀 软件保活工具打包程序")
    print("=" * 50)
    
    try:
        # 1. 检查必需文件
        if not check_requirements():
            return False
        
        # 2. 清理构建文件
        clean_build_files()
        
        # 3. 创建版本信息文件
        create_version_file()
        
        # 4. 构建EXE
        if not build_exe():
            return False
        
        # 5. 检查输出
        if not check_output():
            return False
        
        # 6. 构建后清理
        post_build_cleanup()
        
        print("=" * 50)
        print("🎉 打包完成！")
        print("📁 输出目录: release/")
        print("📦 可执行文件: release/软件保活工具.exe")
        print("📄 使用说明: release/使用说明.txt")
        
        return True
        
    except KeyboardInterrupt:
        print("\n❌ 用户中断打包过程")
        return False
    except Exception as e:
        print(f"❌ 打包过程中出现错误: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
