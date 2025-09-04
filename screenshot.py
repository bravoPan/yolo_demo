import subprocess
import time
import os

# 截图保存文件夹
save_dir = "screenshots"
os.makedirs(save_dir, exist_ok=True)

# 截图数量和间隔
num_screenshots = 5
interval = 0.5  # 秒

# 游戏窗口坐标和大小（自己测量）
x, y = 100, 100
width, height = 800, 600

for i in range(num_screenshots):
    filename = os.path.join(save_dir, f"screenshot_{i+1:03d}.png")
    
    # screencapture -x 不发声、-R 指定区域
    cmd = f"sudo screencapture -x -R{x},{y},{width},{height} {filename}"
    subprocess.run(cmd, shell=True)
    
    print(f"Saved {filename}")
    time.sleep(interval)

print("Done! 100 screenshots saved.")
