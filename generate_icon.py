#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图标生成脚本
为软件保活工具生成ICO图标文件
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

def create_shield_icon(size):
    """创建盾牌图标
    
    Args:
        size (int): 图标尺寸
        
    Returns:
        PIL.Image: 生成的图标图像
    """
    # 创建透明背景的图像
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 计算尺寸比例
    margin = size // 8
    shield_width = size - 2 * margin
    shield_height = int(shield_width * 1.2)
    
    # 盾牌位置
    shield_x = margin
    shield_y = margin
    
    # 绘制背景圆角矩形
    bg_color = (41, 128, 185, 255)  # 深蓝色
    corner_radius = size // 8
    
    # 绘制圆角矩形背景
    draw.rounded_rectangle(
        [2, 2, size-2, size-2],
        radius=corner_radius,
        fill=bg_color,
        outline=(52, 152, 219, 255),
        width=1
    )
    
    # 绘制盾牌形状
    shield_color = (255, 255, 255, 255)  # 白色
    
    # 盾牌的点坐标
    shield_top = shield_y + size // 6
    shield_bottom = shield_y + shield_height - size // 6
    shield_left = shield_x + size // 6
    shield_right = shield_x + shield_width - size // 6
    shield_center_x = shield_left + (shield_right - shield_left) // 2
    shield_tip_y = shield_bottom + size // 8
    
    # 绘制盾牌多边形
    shield_points = [
        (shield_left, shield_top + size // 12),  # 左上
        (shield_left + size // 12, shield_top),  # 左上角
        (shield_right - size // 12, shield_top),  # 右上角
        (shield_right, shield_top + size // 12),  # 右上
        (shield_right, shield_bottom - size // 12),  # 右下
        (shield_center_x, shield_tip_y),  # 底部尖端
        (shield_left, shield_bottom - size // 12),  # 左下
    ]
    
    draw.polygon(shield_points, fill=shield_color)
    
    # 在盾牌内绘制齿轮或心跳线
    if size >= 32:
        # 绘制简单的齿轮
        gear_center_x = shield_center_x
        gear_center_y = shield_top + (shield_bottom - shield_top) // 2
        gear_radius = size // 12
        
        # 绘制齿轮圆心
        draw.ellipse(
            [gear_center_x - gear_radius//2, gear_center_y - gear_radius//2,
             gear_center_x + gear_radius//2, gear_center_y + gear_radius//2],
            fill=bg_color
        )
        
        # 绘制齿轮齿
        for i in range(8):
            angle = i * math.pi / 4
            x1 = gear_center_x + int(gear_radius * 0.7 * math.cos(angle))
            y1 = gear_center_y + int(gear_radius * 0.7 * math.sin(angle))
            x2 = gear_center_x + int(gear_radius * 1.2 * math.cos(angle))
            y2 = gear_center_y + int(gear_radius * 1.2 * math.sin(angle))
            draw.line([x1, y1, x2, y2], fill=bg_color, width=max(1, size//32))
    
    return img

def create_icon_sizes():
    """创建多种尺寸的图标"""
    sizes = [16, 32, 48, 64, 128, 256]
    images = []
    
    for size in sizes:
        print(f"生成 {size}x{size} 图标...")
        img = create_shield_icon(size)
        images.append(img)
    
    return images

def save_ico_file(images, filename="icon.ico"):
    """保存为ICO文件
    
    Args:
        images (list): 图标图像列表
        filename (str): 输出文件名
    """
    try:
        # 保存为ICO格式
        images[0].save(
            filename,
            format='ICO',
            sizes=[(img.width, img.height) for img in images],
            append_images=images[1:]
        )
        print(f"ICO文件已保存: {filename}")
        return True
    except Exception as e:
        print(f"保存ICO文件失败: {e}")
        return False

def main():
    """主函数"""
    print("开始生成软件保活工具图标...")
    
    try:
        # 检查PIL库
        print("检查依赖库...")
        
        # 生成多尺寸图标
        images = create_icon_sizes()
        
        # 保存ICO文件
        if save_ico_file(images, "icon.ico"):
            print("✅ 图标生成成功！")
            print("📁 文件位置: icon.ico")
            
            # 同时保存一个PNG版本用于预览
            images[4].save("icon_preview.png")  # 保存128x128的PNG版本
            print("📁 预览文件: icon_preview.png")
        else:
            print("❌ 图标生成失败！")
            
    except ImportError:
        print("❌ 缺少PIL库，正在尝试安装...")
        import subprocess
        import sys
        
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', 'Pillow'], 
                         capture_output=True, text=True, check=True)
            print("✅ PIL库安装成功，请重新运行此脚本")
        except subprocess.CalledProcessError as e:
            print(f"❌ PIL库安装失败: {e}")
            print("请手动运行: pip install Pillow")
    
    except Exception as e:
        print(f"❌ 生成图标时出错: {e}")

if __name__ == "__main__":
    main()
