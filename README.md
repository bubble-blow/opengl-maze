# Python OpenGL 3D 迷宫示例

这个示例使用 `pygame + PyOpenGL` 渲染一个简单的 3D 迷宫画面，并支持键盘控制视角：

- ↑ 上箭头：前进
- ↓ 下箭头：后退
- ← 左箭头：向左转动视角
- → 右箭头：向右转动视角
- ESC：退出

同时左上角会显示一个**二维小地图**：

- 蓝色块：墙体
- 深色块：可通行区域
- 红色点：玩家当前位置
- 黄色线：玩家当前朝向

## 运行方式

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

> 说明：默认窗口为 1100x700，迷宫地图可以在 `main.py` 的 `MAZE_MAP` 中修改。
