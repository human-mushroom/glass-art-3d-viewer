#!/usr/bin/env python3
"""
使用trimesh和pyrender渲染3D模型到图片
使用OSMesa进行离屏渲染
"""

import os
# 设置环境变量使用OSMesa
os.environ['PYOPENGL_PLATFORM'] = 'osmesa'

import trimesh
import numpy as np
from PIL import Image
import pyrender

def create_cute_glass_bear():
    """创建一个可爱的玻璃小熊模型"""
    meshes = []
    
    # 身体（椭球形）
    body = trimesh.creation.icosphere(subdivisions=3, radius=1.0)
    body.vertices[:, 2] *= 1.2
    body.vertices[:, 0] *= 0.9
    body.vertices[:, 1] *= 0.9
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.7)
    head.vertices[:, 2] += 1.6
    meshes.append(head)
    
    # 耳朵
    left_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.25)
    left_ear.vertices[:, 0] -= 0.45
    left_ear.vertices[:, 2] += 2.2
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.25)
    right_ear.vertices[:, 0] += 0.45
    right_ear.vertices[:, 2] += 2.2
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    nose.vertices[:, 1] += 0.6
    nose.vertices[:, 2] += 1.5
    meshes.append(nose)
    
    # 眼睛
    left_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    left_eye.vertices[:, 0] -= 0.25
    left_eye.vertices[:, 1] += 0.55
    left_eye.vertices[:, 2] += 1.7
    meshes.append(left_eye)
    
    right_eye = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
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
    tail = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    tail.vertices[:, 1] -= 0.9
    tail.vertices[:, 2] -= 0.3
    meshes.append(tail)
    
    # 爱心装饰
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
    
    heart_bottom = trimesh.creation.cone(radius=0.12, height=0.2)
    rotation_matrix = trimesh.transformations.rotation_matrix(np.radians(180), [1, 0, 0])
    heart_bottom.apply_transform(rotation_matrix)
    heart_bottom.vertices[:, 1] += 0.85
    heart_bottom.vertices[:, 2] -= 0.05
    meshes.append(heart_bottom)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def create_glass_bunny():
    """创建一个可爱的玻璃小兔子模型"""
    meshes = []
    
    # 身体
    body = trimesh.creation.icosphere(subdivisions=3, radius=0.8)
    body.vertices[:, 2] *= 1.1
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.55)
    head.vertices[:, 2] += 1.2
    meshes.append(head)
    
    # 长耳朵
    left_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    left_ear.vertices[:, 2] *= 3.5
    left_ear.vertices[:, 0] -= 0.25
    left_ear.vertices[:, 2] += 2.2
    rotation = trimesh.transformations.rotation_matrix(np.radians(-15), [0, 1, 0])
    left_ear.apply_transform(rotation)
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.icosphere(subdivisions=2, radius=0.15)
    right_ear.vertices[:, 2] *= 3.5
    right_ear.vertices[:, 0] += 0.25
    right_ear.vertices[:, 2] += 2.2
    rotation = trimesh.transformations.rotation_matrix(np.radians(15), [0, 1, 0])
    right_ear.apply_transform(rotation)
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.08)
    nose.vertices[:, 1] += 0.5
    nose.vertices[:, 2] += 1.15
    meshes.append(nose)
    
    # 眼睛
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
    
    # 脚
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
    
    # 尾巴
    tail = trimesh.creation.icosphere(subdivisions=2, radius=0.18)
    tail.vertices[:, 1] -= 0.75
    tail.vertices[:, 2] -= 0.2
    meshes.append(tail)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def create_glass_cat():
    """创建一个可爱的玻璃小猫模型"""
    meshes = []
    
    # 身体
    body = trimesh.creation.icosphere(subdivisions=3, radius=0.85)
    body.vertices[:, 2] *= 1.15
    body.vertices[:, 1] *= 0.95
    meshes.append(body)
    
    # 头部
    head = trimesh.creation.icosphere(subdivisions=3, radius=0.6)
    head.vertices[:, 2] += 1.3
    head.vertices[:, 1] *= 0.9
    meshes.append(head)
    
    # 三角形耳朵
    left_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    left_ear.vertices[:, 0] -= 0.35
    left_ear.vertices[:, 2] += 1.95
    rotation = trimesh.transformations.rotation_matrix(np.radians(-20), [0, 1, 0])
    left_ear.apply_transform(rotation)
    meshes.append(left_ear)
    
    right_ear = trimesh.creation.cone(radius=0.18, height=0.35)
    right_ear.vertices[:, 0] += 0.35
    right_ear.vertices[:, 2] += 1.95
    rotation = trimesh.transformations.rotation_matrix(np.radians(20), [0, 1, 0])
    right_ear.apply_transform(rotation)
    meshes.append(right_ear)
    
    # 鼻子
    nose = trimesh.creation.icosphere(subdivisions=2, radius=0.07)
    nose.vertices[:, 1] += 0.55
    nose.vertices[:, 2] += 1.25
    meshes.append(nose)
    
    # 眼睛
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
    
    # 脚
    for x_offset in [-0.4, 0.4]:
        for y_offset in [-0.2, 0.2]:
            foot = trimesh.creation.icosphere(subdivisions=2, radius=0.18)
            foot.vertices[:, 0] += x_offset
            foot.vertices[:, 1] += y_offset
            foot.vertices[:, 2] -= 0.95
            meshes.append(foot)
    
    # 尾巴
    for i in range(6):
        tail_segment = trimesh.creation.icosphere(subdivisions=2, radius=0.1 - i*0.01)
        angle = i * 0.3
        tail_segment.vertices[:, 1] -= 0.8 + i * 0.15
        tail_segment.vertices[:, 2] += -0.3 + i * 0.2
        tail_segment.vertices[:, 0] += np.sin(angle) * 0.1
        meshes.append(tail_segment)
    
    combined = trimesh.util.concatenate(meshes)
    return combined

def render_with_pyrender(mesh, output_path, color=[0.67, 0.86, 1.0, 0.85], resolution=(800, 800)):
    """使用pyrender渲染模型"""
    # 创建pyrender场景
    scene = pyrender.Scene(bg_color=[0.1, 0.12, 0.18, 1.0], ambient_light=[0.3, 0.3, 0.3])
    
    # 创建材质 - 玻璃效果
    material = pyrender.MetallicRoughnessMaterial(
        baseColorFactor=color,
        metallicFactor=0.0,
        roughnessFactor=0.1,
        alphaMode='BLEND'
    )
    
    # 转换trimesh到pyrender mesh
    mesh_pyrender = pyrender.Mesh.from_trimesh(mesh, material=material)
    scene.add(mesh_pyrender)
    
    # 添加灯光
    light1 = pyrender.DirectionalLight(color=[1.0, 1.0, 1.0], intensity=2.0)
    light_pose1 = np.array([
        [1, 0, 0, 0],
        [0, 0.866, -0.5, 5],
        [0, 0.5, 0.866, 5],
        [0, 0, 0, 1]
    ])
    scene.add(light1, pose=light_pose1)
    
    light2 = pyrender.DirectionalLight(color=[1.0, 0.8, 0.9], intensity=1.0)
    light_pose2 = np.array([
        [1, 0, 0, 0],
        [0, 0.866, 0.5, -3],
        [0, -0.5, 0.866, 3],
        [0, 0, 0, 1]
    ])
    scene.add(light2, pose=light_pose2)
    
    # 点光源
    point_light = pyrender.PointLight(color=[0.4, 0.8, 1.0], intensity=5.0)
    point_light_pose = np.eye(4)
    point_light_pose[:3, 3] = [0, 3, 3]
    scene.add(point_light, pose=point_light_pose)
    
    # 设置相机
    camera = pyrender.PerspectiveCamera(yfov=np.pi / 4.0)
    camera_pose = np.array([
        [0.866, 0, 0.5, 3],
        [0.15, 0.95, -0.26, 2],
        [-0.47, 0.3, 0.82, 5],
        [0, 0, 0, 1]
    ])
    scene.add(camera, pose=camera_pose)
    
    # 渲染
    r = pyrender.OffscreenRenderer(resolution[0], resolution[1])
    color_img, depth = r.render(scene)
    r.delete()
    
    # 保存图片
    img = Image.fromarray(color_img)
    img.save(output_path)
    print(f"渲染完成: {output_path}")

def main():
    output_dir = '/home/ubuntu/glass_art_3d'
    
    print("创建并渲染玻璃小熊...")
    bear = create_cute_glass_bear()
    render_with_pyrender(bear, os.path.join(output_dir, 'bear_preview.png'), 
                        color=[0.67, 0.86, 1.0, 0.85])
    
    print("\n创建并渲染玻璃小兔子...")
    bunny = create_glass_bunny()
    render_with_pyrender(bunny, os.path.join(output_dir, 'bunny_preview.png'),
                        color=[1.0, 0.75, 0.85, 0.85])
    
    print("\n创建并渲染玻璃小猫...")
    cat = create_glass_cat()
    render_with_pyrender(cat, os.path.join(output_dir, 'cat_preview.png'),
                        color=[0.85, 1.0, 0.75, 0.85])
    
    print("\n所有渲染完成！")

if __name__ == "__main__":
    main()
