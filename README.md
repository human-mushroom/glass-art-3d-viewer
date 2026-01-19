# 玻璃艺术3D模型自动生成项目

## 项目概述

本项目通过编程方式自动生成具有艺术感、玻璃质地的可爱3D物品。项目包含三个可爱的玻璃质感小动物模型：小熊、小兔子和小猫。

## 技术调研结果

### 在线3D模型制作技术方案

| 技术方案 | 特点 | 适用场景 | 优势 | 劣势 |
|---------|------|---------|------|------|
| **Three.js** | JavaScript 3D库 | Web端实时渲染 | 支持高质量玻璃材质(MeshPhysicalMaterial)、实时交互 | 需要浏览器WebGL支持 |
| **trimesh (Python)** | Python 3D网格处理库 | 程序化几何体生成 | 简单易用、支持多种导出格式 | 渲染能力有限 |
| **Blender Python API** | 专业3D软件 | 复杂模型创建 | 功能强大、专业级渲染 | 学习曲线陡峭 |
| **PyVista** | Python 3D可视化 | 科学可视化 | 简单直观 | 艺术效果有限 |

### 选定技术栈

**Python trimesh + Three.js + matplotlib**

1. **trimesh**：用于程序化生成3D几何体
2. **Three.js**：用于Web端实时渲染玻璃效果
3. **matplotlib**：用于静态渲染预览图

## 玻璃材质实现

### Three.js MeshPhysicalMaterial 关键参数

```javascript
const glassMaterial = new THREE.MeshPhysicalMaterial({
    color: 0xaaddff,        // 淡蓝色
    metalness: 0,           // 非金属
    roughness: 0.05,        // 低粗糙度（光滑）
    transmission: 0.95,     // 高透射率（玻璃效果）
    thickness: 2.0,         // 材质厚度
    ior: 1.5,              // 折射率（玻璃约1.5）
    clearcoat: 0.5,        // 清漆层
    transparent: true,
    side: THREE.DoubleSide
});
```

### 关键参数说明

| 参数 | 范围 | 说明 |
|-----|------|------|
| transmission | 0-1 | 透射率，1为完全透明 |
| ior | 1-2.5 | 折射率，玻璃约1.5，水晶约2.0 |
| roughness | 0-1 | 粗糙度，0为完全光滑 |
| thickness | 0-10 | 材质厚度，影响折射效果 |
| clearcoat | 0-1 | 清漆层强度 |

## 生成的3D模型

### 1. 玻璃小熊 (Glass Bear)
- 淡蓝色玻璃质感
- 圆润可爱的身体
- 带有爱心装饰

### 2. 玻璃小兔子 (Glass Bunny)
- 粉色玻璃质感
- 长耳朵设计
- 毛茸茸的小尾巴

### 3. 玻璃小猫 (Glass Cat)
- 淡绿色玻璃质感
- 三角形耳朵
- 弯曲的尾巴

## 项目文件结构

```
glass_art_3d/
├── create_glass_bear.py      # 3D模型生成脚本
├── render_matplotlib.py      # matplotlib渲染脚本
├── simple.html               # Three.js Web查看器
├── glass_bear.glb           # 小熊模型 (GLB格式)
├── glass_bear.obj           # 小熊模型 (OBJ格式)
├── glass_bunny.glb          # 小兔子模型 (GLB格式)
├── glass_bunny.obj          # 小兔子模型 (OBJ格式)
├── glass_cat.glb            # 小猫模型 (GLB格式)
├── glass_cat.obj            # 小猫模型 (OBJ格式)
├── bear_preview.png         # 小熊预览图
├── bunny_preview.png        # 小兔子预览图
├── cat_preview.png          # 小猫预览图
└── glass_art_collection.png # 合集展示图
```

## 使用方法

### 1. 生成3D模型
```bash
python3 create_glass_bear.py
```

### 2. 渲染预览图
```bash
python3 render_matplotlib.py
```

### 3. Web端查看（需要HTTP服务器）
```bash
python3 -m http.server 8080
# 访问 http://localhost:8080/simple.html
```

## 技术亮点

1. **程序化建模**：通过代码自动生成3D几何体，无需手动建模
2. **玻璃材质模拟**：使用物理基础渲染(PBR)实现逼真的玻璃效果
3. **多格式导出**：支持GLB和OBJ格式，兼容各种3D软件
4. **交互式查看**：Web端支持实时调整材质参数

## 依赖安装

```bash
pip install trimesh numpy scipy matplotlib pillow
```

## 许可证

MIT License
