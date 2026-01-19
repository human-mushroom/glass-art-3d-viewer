#!/usr/bin/env python3
"""
使用matplotlib进行3D模型渲染
"""

import trimesh
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端

def create_cute_glass_bear():
    """创建一个可爱的玻璃小熊模型"""
    meshes = []
    
    # 身体（椭球形）
    body = trimesh.creation.icosphere(subdivisions=2, radius=1.0)
    body.vertices[:, 2] *= 1.2
    body.vertices[:, 0] *= 0.9
    body.vertices[:, 1] *= 0.9
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=2, radius=0.7)
    head.vertices[:, 2] += 1.6
    meshes.append(head)
    
    # 耳朵
    left_ear = trimesh.creation.icosphere(subdivisions=1, radius=0.25)
    left_ear.vertices[:, 0] -= 0.45
    left_ear.vertices[:, 2] += 2.2
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.icosphere(subdivisions=1, radius=0.25)
    right_ear.vertices[:, 0] += 0.45
    right_ear.vertices[:, 2] += 2.2
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=1, radius=0.15)
    nose.vertices[:, 1] += 0.6
    nose.vertices[:, 2] += 1.5
    meshes.append(nose)
    
    # 眼睛
    left_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.1)
    left_eye.vertices[:, 0] -= 0.25
    left_eye.vertices[:, 1] += 0.55
    left_eye.vertices[:, 2] += 1.7
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.1)
    right_eye.vertices[:, 0] += 0.25
    right_eye.vertices[:, 1] += 0.55
    right_eye.vertices[:, 2] += 1.7
    meshes.append(right_eye)
    
    # 手臂
    left_arm = trimesh.creation.capsule(height=0.5, radius=0.2)
    rotation_matrix = trimesh.transformations.rotation_matrix(np.radians(45), [0, 1, 0])
    left_arm.apply_transform(rotation_matrix)
    left_arm.vertices[:, 0] -= 0.9
    left_arm.vertices[:, 2] += 0.3
    meshes.append(left_arm)
    
    right_arm = trimesh.creation.capsule(height=0.5, radius=0.2)
    rotation_matrix = trimesh.transformations.rotation_matrix(np.radians(-45), [0, 1, 0])
    right_arm.apply_transform(rotation_matrix)
    right_arm.vertices[:, 0] += 0.9
    right_arm.vertices[:, 2] += 0.3
    meshes.append(right_arm)
    
    # 腿
    left_leg = trimesh.creation.capsule(height=0.4, radius=0.22)
    left_leg.vertices[:, 0] -= 0.4
    left_leg.vertices[:, 2] -= 1.0
    meshes.append(left_leg)
    
    right_leg = trimesh.creation.capsule(height=0.4, radius=0.22)
    right_leg.vertices[:, 0] += 0.4
    right_leg.vertices[:, 2] -= 1.0
    meshes.append(right_leg)
    
    # 尾巴
    tail = trimesh.creation.icosphere(subdivisions=1, radius=0.15)
    tail.vertices[:, 1] -= 0.9
    tail.vertices[:, 2] -= 0.3
    meshes.append(tail)
    
    # 爱心装饰
    heart_left = trimesh.creation.icosphere(subdivisions=1, radius=0.12)
    heart_left.vertices[:, 0] -= 0.08
    heart_left.vertices[:, 1] += 0.85
    heart_left.vertices[:, 2] += 0.1
    meshes.append(heart_left)
    
    heart_right = trimesh.creation.icosphere(subdivisions=1, radius=0.12)
    heart_right.vertices[:, 0] += 0.08
    heart_right.vertices[:, 1] += 0.85
    heart_right.vertices[:, 2] += 0.1
    meshes.append(heart_right)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def create_glass_bunny():
    """创建一个可爱的玻璃小兔子模型"""
    meshes = []
    
    # 身体
    body = trimesh.creation.icosphere(subdivisions=2, radius=0.8)
    body.vertices[:, 2] *= 1.1
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=2, radius=0.55)
    head.vertices[:, 2] += 1.2
    meshes.append(head)
    
    # 长耳朵
    left_ear = trimesh.creation.icosphere(subdivisions=1, radius=0.15)
    left_ear.vertices[:, 2] *= 3.5
    left_ear.vertices[:, 0] -= 0.25
    left_ear.vertices[:, 2] += 2.2
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.icosphere(subdivisions=1, radius=0.15)
    right_ear.vertices[:, 2] *= 3.5
    right_ear.vertices[:, 0] += 0.25
    right_ear.vertices[:, 2] += 2.2
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=1, radius=0.08)
    nose.vertices[:, 1] += 0.5
    nose.vertices[:, 2] += 1.15
    meshes.append(nose)
    
    # 眼睛
    left_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.08)
    left_eye.vertices[:, 0] -= 0.2
    left_eye.vertices[:, 1] += 0.45
    left_eye.vertices[:, 2] += 1.35
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.08)
    right_eye.vertices[:, 0] += 0.2
    right_eye.vertices[:, 1] += 0.45
    right_eye.vertices[:, 2] += 1.35
    meshes.append(right_eye)
    
    # 脚
    left_foot = trimesh.creation.icosphere(subdivisions=1, radius=0.2)
    left_foot.vertices[:, 2] *= 0.6
    left_foot.vertices[:, 1] *= 1.3
    left_foot.vertices[:, 0] -= 0.35
    left_foot.vertices[:, 2] -= 0.8
    meshes.append(left_foot)
    
    right_foot = trimesh.creation.icosphere(subdivisions=1, radius=0.2)
    right_foot.vertices[:, 2] *= 0.6
    right_foot.vertices[:, 1] *= 1.3
    right_foot.vertices[:, 0] += 0.35
    right_foot.vertices[:, 2] -= 0.8
    meshes.append(right_foot)
    
    # 尾巴
    tail = trimesh.creation.icosphere(subdivisions=1, radius=0.18)
    tail.vertices[:, 1] -= 0.75
    tail.vertices[:, 2] -= 0.2
    meshes.append(tail)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def create_glass_cat():
    """创建一个可爱的玻璃小猫模型"""
    meshes = []
    
    # 身体
    body = trimesh.creation.icosphere(subdivisions=2, radius=0.85)
    body.vertices[:, 2] *= 1.15
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=2, radius=0.6)
    head.vertices[:, 2] += 1.3
    meshes.append(head)
    
    # 三角形耳朵
    left_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    left_ear.vertices[:, 0] -= 0.35
    left_ear.vertices[:, 2] += 1.95
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    right_ear.vertices[:, 0] += 0.35
    right_ear.vertices[:, 2] += 1.95
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=1, radius=0.07)
    nose.vertices[:, 1] += 0.55
    nose.vertices[:, 2] += 1.25
    meshes.append(nose)
    
    # 眼睛
    left_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.12)
    left_eye.vertices[:, 0] -= 0.22
    left_eye.vertices[:, 1] += 0.48
    left_eye.vertices[:, 2] += 1.4
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=1, radius=0.12)
    right_eye.vertices[:, 0] += 0.22
    right_eye.vertices[:, 1] += 0.48
    right_eye.vertices[:, 2] += 1.4
    meshes.append(right_eye)
    
    # 脚
    for x_offset in [-0.4, 0.4]:
        for y_offset in [-0.2, 0.2]:
            foot = trimesh.creation.icosphere(subdivisions=1, radius=0.18)
            foot.vertices[:, 0] += x_offset
            foot.vertices[:, 1] += y_offset
            foot.vertices[:, 2] -= 0.95
            meshes.append(foot)
    
    # 尾巴
    for i in range(4):
        tail_segment = trimesh.creation.icosphere(subdivisions=1, radius=0.1 - i*0.015)
        tail_segment.vertices[:, 1] -= 0.8 + i * 0.2
        tail_segment.vertices[:, 2] += -0.3 + i * 0.25
        meshes.append(tail_segment)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def render_mesh_matplotlib(mesh, output_path, face_color, title, elev=20, azim=45):
    """使用matplotlib渲染3D网格"""
    fig = plt.figure(figsize=(10, 10), facecolor='#1a1a2e')
    ax = fig.add_subplot(111, projection='3d', facecolor='#1a1a2e')
    
    # 获取顶点和面
    vertices = mesh.vertices
    faces = mesh.faces
    
    # 创建多边形集合
    triangles = vertices[faces]
    
    # 计算法向量用于着色
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    normals = normals / np.linalg.norm(normals, axis=1, keepdims=True)
    
    # 光照方向
    light_dir = np.array([0.5, 0.5, 1.0])
    light_dir = light_dir / np.linalg.norm(light_dir)
    
    # 计算光照强度
    intensity = np.abs(np.dot(normals, light_dir))
    intensity = 0.3 + 0.7 * intensity  # 环境光 + 漫反射
    
    # 创建颜色数组
    colors = np.zeros((len(faces), 4))
    colors[:, 0] = face_color[0] * intensity
    colors[:, 1] = face_color[1] * intensity
    colors[:, 2] = face_color[2] * intensity
    colors[:, 3] = face_color[3]  # alpha
    
    # 添加多边形
    poly = Poly3DCollection(triangles, facecolors=colors, edgecolors='none', alpha=0.85)
    ax.add_collection3d(poly)
    
    # 设置坐标轴范围
    max_range = np.max(np.abs(vertices)) * 1.2
    ax.set_xlim([-max_range, max_range])
    ax.set_ylim([-max_range, max_range])
    ax.set_zlim([-max_range, max_range])
    
    # 设置视角
    ax.view_init(elev=elev, azim=azim)
    
    # 隐藏坐标轴
    ax.set_axis_off()
    
    # 添加标题
    ax.set_title(title, color='white', fontsize=20, pad=20)
    
    # 保存图片
    plt.savefig(output_path, dpi=150, bbox_inches='tight', 
                facecolor='#1a1a2e', edgecolor='none')
    plt.close()
    print(f"渲染完成: {output_path}")

def main():
    output_dir = '/home/ubuntu/glass_art_3d'
    
    print("创建并渲染玻璃小熊...")
    bear = create_cute_glass_bear()
    render_mesh_matplotlib(bear, f'{output_dir}/bear_preview.png', 
                          face_color=[0.67, 0.86, 1.0, 0.85],
                          title='🐻 Glass Bear')
    
    print("创建并渲染玻璃小兔子...")
    bunny = create_glass_bunny()
    render_mesh_matplotlib(bunny, f'{output_dir}/bunny_preview.png',
                          face_color=[1.0, 0.75, 0.85, 0.85],
                          title='🐰 Glass Bunny')
    
    print("创建并渲染玻璃小猫...")
    cat = create_glass_cat()
    render_mesh_matplotlib(cat, f'{output_dir}/cat_preview.png',
                          face_color=[0.75, 1.0, 0.85, 0.85],
                          title='🐱 Glass Cat')
    
    # 创建组合展示图
    print("创建组合展示图...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor='#1a1a2e',
                            subplot_kw={'projection': '3d'})
    
    models = [
        (bear, [0.67, 0.86, 1.0, 0.85], '🐻 Glass Bear'),
        (bunny, [1.0, 0.75, 0.85, 0.85], '🐰 Glass Bunny'),
        (cat, [0.75, 1.0, 0.85, 0.85], '🐱 Glass Cat')
    ]
    
    for ax, (mesh, face_color, title) in zip(axes, models):
        ax.set_facecolor('#1a1a2e')
        
        vertices = mesh.vertices
        faces = mesh.faces
        triangles = vertices[faces]
        
        normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
        norms = np.linalg.norm(normals, axis=1, keepdims=True)
        norms[norms == 0] = 1
        normals = normals / norms
        
        light_dir = np.array([0.5, 0.5, 1.0])
        light_dir = light_dir / np.linalg.norm(light_dir)
        
        intensity = np.abs(np.dot(normals, light_dir))
        intensity = 0.3 + 0.7 * intensity
        
        colors = np.zeros((len(faces), 4))
        colors[:, 0] = face_color[0] * intensity
        colors[:, 1] = face_color[1] * intensity
        colors[:, 2] = face_color[2] * intensity
        colors[:, 3] = face_color[3]
        
        poly = Poly3DCollection(triangles, facecolors=colors, edgecolors='none', alpha=0.85)
        ax.add_collection3d(poly)
        
        max_range = np.max(np.abs(vertices)) * 1.2
        ax.set_xlim([-max_range, max_range])
        ax.set_ylim([-max_range, max_range])
        ax.set_zlim([-max_range, max_range])
        
        ax.view_init(elev=20, azim=45)
        ax.set_axis_off()
        ax.set_title(title, color='white', fontsize=14, pad=10)
    
    plt.suptitle('✨ Glass Art 3D Collection ✨', color='#ff6b9d', fontsize=20, y=0.95)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/glass_art_collection.png', dpi=150, 
                bbox_inches='tight', facecolor='#1a1a2e', edgecolor='none')
    plt.close()
    print(f"组合图渲染完成: {output_dir}/glass_art_collection.png")
    
    print("\n所有渲染完成！")

if __name__ == "__main__":
    main()
