#!/usr/bin/env python3
"""
创建一个可爱的玻璃小熊3D模型
使用trimesh库程序化生成几何体
"""

import trimesh
import numpy as np

def create_cute_glass_bear():
    """创建一个可爱的玻璃小熊模型"""
    meshes = []
    
    # ===== 身体（椭球形，圆润可爱）=====
    body = trimesh.creation.icosphere(subdivisions=3, radius=1.0)
    # 拉伸成椭球形
    body.vertices[:, 2] *= 1.2  # Z轴拉伸
    body.vertices[:, 0] *= 0.9  # X轴稍微压缩
    body.vertices[:, 1] *= 0.9  # Y轴稍微压缩
    meshes.append(body)
    
    # ===== 头部（圆形）=====
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.7)
    head.vertices[:, 2] += 1.6  # 移到身体上方
    meshes.append(head)
    
    # ===== 耳朵（两个小球）=====
    # 左耳
    left_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.25)
    left_ear.vertices[:, 0] -= 0.45  # 左移
    left_ear.vertices[:, 2] += 2.2   # 上移
    meshes.append(left_ear)
    
    # 右耳
    right_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.25)
    right_ear.vertices[:, 0] += 0.45  # 右移
    right_ear.vertices[:, 2] += 2.2   # 上移
    meshes.append(right_ear)
    
    # ===== 鼻子（小椭球）=====
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    nose.vertices[:, 1] += 0.6   # 前移
    nose.vertices[:, 2] += 1.5   # 上移到头部位置
    nose.vertices[:, 2] *= 0.8   # 稍微压扁
    meshes.append(nose)
    
    # ===== 眼睛（两个小球）=====
    # 左眼
    left_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    left_eye.vertices[:, 0] -= 0.25  # 左移
    left_eye.vertices[:, 1] += 0.55  # 前移
    left_eye.vertices[:, 2] += 1.7   # 上移
    meshes.append(left_eye)
    
    # 右眼
    right_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    right_eye.vertices[:, 0] += 0.25  # 右移
    right_eye.vertices[:, 1] += 0.55  # 前移
    right_eye.vertices[:, 2] += 1.7   # 上移
    meshes.append(right_eye)
    
    # ===== 手臂（两个胶囊形）=====
    # 左臂
    left_arm = trimesh.creation.capsule(height=0.5, radius=0.2)
    # 旋转手臂
    rotation_matrix = trimesh.transformations.rotation_matrix(
        np.radians(45), [0, 1, 0]  # 绕Y轴旋转
    )
    left_arm.apply_transform(rotation_matrix)
    left_arm.vertices[:, 0] -= 0.9   # 左移
    left_arm.vertices[:, 2] += 0.3   # 稍微上移
    meshes.append(left_arm)
    
    # 右臂
    right_arm = trimesh.creation.capsule(height=0.5, radius=0.2)
    rotation_matrix = trimesh.transformations.rotation_matrix(
        np.radians(-45), [0, 1, 0]  # 绕Y轴旋转
    )
    right_arm.apply_transform(rotation_matrix)
    right_arm.vertices[:, 0] += 0.9   # 右移
    right_arm.vertices[:, 2] += 0.3   # 稍微上移
    meshes.append(right_arm)
    
    # ===== 腿（两个圆柱+球形脚）=====
    # 左腿
    left_leg = trimesh.creation.capsule(height=0.4, radius=0.22)
    left_leg.vertices[:, 0] -= 0.4   # 左移
    left_leg.vertices[:, 2] -= 1.0   # 下移
    meshes.append(left_leg)
    
    # 右腿
    right_leg = trimesh.creation.capsule(height=0.4, radius=0.22)
    right_leg.vertices[:, 0] += 0.4   # 右移
    right_leg.vertices[:, 2] -= 1.0   # 下移
    meshes.append(right_leg)
    
    # ===== 小尾巴（小球）=====
    tail = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    tail.vertices[:, 1] -= 0.9   # 后移
    tail.vertices[:, 2] -= 0.3   # 稍微下移
    meshes.append(tail)
    
    # ===== 肚子上的爱心装饰 =====
    # 用两个球和一个三角形组合成爱心形状
    heart_left = trimesh.creation.icosphere(subdivisions=2, radius=0.12)
    heart_left.vertices[:, 0] -= 0.08
    heart_left.vertices[:, 1] += 0.85
    heart_left.vertices[:, 2] += 0.1
    meshes.append(heart_left)
    
    heart_right = trimesh.creation.icosphere(subdivisions=2, radius=0.12)
    heart_right.vertices[:, 0] += 0.08
    heart_right.vertices[:, 1] += 0.85
    heart_right.vertices[:, 2] += 0.1
    meshes.append(heart_right)
    
    # 爱心底部（小三角锥）
    heart_bottom = trimesh.creation.cone(radius=0.12, height=0.2)
    # 旋转使尖端朝下
    rotation_matrix = trimesh.transformations.rotation_matrix(
        np.radians(180), [1, 0, 0]
    )
    heart_bottom.apply_transform(rotation_matrix)
    heart_bottom.vertices[:, 1] += 0.85
    heart_bottom.vertices[:, 2] -= 0.05
    meshes.append(heart_bottom)
    
    # 合并所有网格
    combined = trimesh.util.concatenate(meshes)
    
    # 平滑处理
    # combined = combined.smoothed()  # 移除平滑处理
    
    return combined

def create_glass_bunny():
    """创建一个可爱的玻璃小兔子模型"""
    meshes = []
    
    # ===== 身体（椭球形）=====
    body = trimesh.creation.icosphere(subdivisions=3, radius=0.8)
    body.vertices[:, 2] *= 1.1
    meshes.append(body)
    
    # ===== 头部 =====
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.55)
    head.vertices[:, 2] += 1.2
    meshes.append(head)
    
    # ===== 长耳朵（椭球形）=====
    # 左耳
    left_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    left_ear.vertices[:, 2] *= 3.5  # 拉长
    left_ear.vertices[:, 0] -= 0.25
    left_ear.vertices[:, 2] += 2.2
    # 稍微倾斜
    rotation = trimesh.transformations.rotation_matrix(np.radians(-15), [0, 1, 0])
    left_ear.apply_transform(rotation)
    meshes.append(left_ear)
    
    # 右耳
    right_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    right_ear.vertices[:, 2] *= 3.5
    right_ear.vertices[:, 0] += 0.25
    right_ear.vertices[:, 2] += 2.2
    rotation = trimesh.transformations.rotation_matrix(np.radians(15), [0, 1, 0])
    right_ear.apply_transform(rotation)
    meshes.append(right_ear)
    
    # ===== 鼻子 =====
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.08)
    nose.vertices[:, 1] += 0.5
    nose.vertices[:, 2] += 1.15
    meshes.append(nose)
    
    # ===== 眼睛 =====
    left_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.08)
    left_eye.vertices[:, 0] -= 0.2
    left_eye.vertices[:, 1] += 0.45
    left_eye.vertices[:, 2] += 1.35
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.08)
    right_eye.vertices[:, 0] += 0.2
    right_eye.vertices[:, 1] += 0.45
    right_eye.vertices[:, 2] += 1.35
    meshes.append(right_eye)
    
    # ===== 脚 =====
    left_foot = trimesh.creation.icosphere(subdivisions=2, radius=0.2)
    left_foot.vertices[:, 2] *= 0.6
    left_foot.vertices[:, 1] *= 1.3
    left_foot.vertices[:, 0] -= 0.35
    left_foot.vertices[:, 2] -= 0.8
    left_foot.vertices[:, 1] += 0.15
    meshes.append(left_foot)
    
    right_foot = trimesh.creation.icosphere(subdivisions=2, radius=0.2)
    right_foot.vertices[:, 2] *= 0.6
    right_foot.vertices[:, 1] *= 1.3
    right_foot.vertices[:, 0] += 0.35
    right_foot.vertices[:, 2] -= 0.8
    right_foot.vertices[:, 1] += 0.15
    meshes.append(right_foot)
    
    # ===== 小尾巴（毛茸茸的球）=====
    tail = trimesh.creation.icosphere(subdivisions=2, radius=0.18)
    tail.vertices[:, 1] -= 0.75
    tail.vertices[:, 2] -= 0.2
    meshes.append(tail)
    
    # 合并
    combined = trimesh.util.concatenate(meshes)
    # combined = combined.smoothed()  # 移除平滑处理
    
    return combined

def create_glass_cat():
    """创建一个可爱的玻璃小猫模型"""
    meshes = []
    
    # ===== 身体 =====
    body = trimesh.creation.icosphere(subdivisions=3, radius=0.85)
    body.vertices[:, 2] *= 1.15
    body.vertices[:, 1] *= 0.95
    meshes.append(body)
    
    # ===== 头部 =====
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.6)
    head.vertices[:, 2] += 1.3
    head.vertices[:, 1] *= 0.9
    meshes.append(head)
    
    # ===== 三角形耳朵 =====
    # 左耳
    left_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    left_ear.vertices[:, 0] -= 0.35
    left_ear.vertices[:, 2] += 1.95
    # 稍微倾斜
    rotation = trimesh.transformations.rotation_matrix(np.radians(-20), [0, 1, 0])
    left_ear.apply_transform(rotation)
    meshes.append(left_ear)
    
    # 右耳
    right_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    right_ear.vertices[:, 0] += 0.35
    right_ear.vertices[:, 2] += 1.95
    rotation = trimesh.transformations.rotation_matrix(np.radians(20), [0, 1, 0])
    right_ear.apply_transform(rotation)
    meshes.append(right_ear)
    
    # ===== 鼻子 =====
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.07)
    nose.vertices[:, 1] += 0.55
    nose.vertices[:, 2] += 1.25
    meshes.append(nose)
    
    # ===== 眼睛（大眼睛更可爱）=====
    left_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.12)
    left_eye.vertices[:, 0] -= 0.22
    left_eye.vertices[:, 1] += 0.48
    left_eye.vertices[:, 2] += 1.4
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.12)
    right_eye.vertices[:, 0] += 0.22
    right_eye.vertices[:, 1] += 0.48
    right_eye.vertices[:, 2] += 1.4
    meshes.append(right_eye)
    
    # ===== 脚 =====
    for x_offset in [-0.4, 0.4]:
        for y_offset in [-0.2, 0.2]:
            foot = trimesh.creation.icosphere(subdivisions=2, radius=0.18)
            foot.vertices[:, 0] += x_offset
            foot.vertices[:, 1] += y_offset
            foot.vertices[:, 2] -= 0.95
            meshes.append(foot)
    
    # ===== 尾巴（弯曲的圆柱）=====
    # 用多个球组成弯曲的尾巴
    for i in range(6):
        tail_segment = trimesh.creation.icosphere(subdivisions=2, radius=0.1 - i*0.01)
        angle = i * 0.3
        tail_segment.vertices[:, 1] -= 0.8 + i * 0.15
        tail_segment.vertices[:, 2] += -0.3 + i * 0.2
        tail_segment.vertices[:, 0] += np.sin(angle) * 0.1
        meshes.append(tail_segment)
    
    # 合并
    combined = trimesh.util.concatenate(meshes)
    # combined = combined.smoothed()  # 移除平滑处理
    
    return combined

def main():
    """主函数：创建并导出3D模型"""
    print("正在创建可爱的玻璃小熊模型...")
    bear = create_cute_glass_bear()
    bear.export('/home/ubuntu/glass_art_3d/glass_bear.glb')
    bear.export('/home/ubuntu/glass_art_3d/glass_bear.obj')
    print(f"小熊模型已保存！顶点数: {len(bear.vertices)}, 面数: {len(bear.faces)}")
    
    print("\n正在创建可爱的玻璃小兔子模型...")
    bunny = create_glass_bunny()
    bunny.export('/home/ubuntu/glass_art_3d/glass_bunny.glb')
    bunny.export('/home/ubuntu/glass_art_3d/glass_bunny.obj')
    print(f"小兔子模型已保存！顶点数: {len(bunny.vertices)}, 面数: {len(bunny.faces)}")
    
    print("\n正在创建可爱的玻璃小猫模型...")
    cat = create_glass_cat()
    cat.export('/home/ubuntu/glass_art_3d/glass_cat.glb')
    cat.export('/home/ubuntu/glass_art_3d/glass_cat.obj')
    print(f"小猫模型已保存！顶点数: {len(cat.vertices)}, 面数: {len(cat.faces)}")
    
    print("\n所有模型创建完成！")
    print("导出文件：")
    print("  - glass_bear.glb / glass_bear.obj")
    print("  - glass_bunny.glb / glass_bunny.obj")
    print("  - glass_cat.glb / glass_cat.obj")

if __name__ == "__main__":
    main()
