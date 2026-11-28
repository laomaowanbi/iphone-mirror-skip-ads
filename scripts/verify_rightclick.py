#!/usr/bin/env python3
"""自检：向菜单栏图标发真实右键（CGEvent）→ 等 1.5s 截全屏 → ESC 关菜单。
用法：python scripts/verify_rightclick.py [截图输出路径]
"""
import re
import time
import subprocess
import sys
import Quartz

LOG = "/Users/nantiange/projects/iphone镜像去广告/logs/ad_monitor.log"
m = None
with open(LOG, encoding="utf-8") as f:
    for line in f:
        mm = re.search(r"菜单栏图标 .*中心\((\d+),(\d+)\)", line)
        if mm:
            m = mm
if m is None:
    print("日志里没找到图标坐标，先确认 app 在跑")
    sys.exit(1)
cx, cy = int(m.group(1)), int(m.group(2))
print(f"图标中心坐标（左上原点）: ({cx}, {cy})", flush=True)


def post(t):
    ev = Quartz.CGEventCreateMouseEvent(None, t, (cx, cy),
                                        Quartz.kCGMouseButtonRight)
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)


post(Quartz.kCGEventRightMouseDown)
time.sleep(0.08)
post(Quartz.kCGEventRightMouseUp)
time.sleep(1.5)
out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/menu_check.png"
subprocess.run(["screencapture", "-x", out])
print(f"截图已存: {out}", flush=True)

# ESC 关闭菜单（keycode 53；PyObjC 没暴露 kVK_* 宏，直接用数字）
kd = Quartz.CGEventCreateKeyboardEvent(None, 53, True)
ku = Quartz.CGEventCreateKeyboardEvent(None, 53, False)
Quartz.CGEventPost(Quartz.kCGHIDEventTap, kd)
time.sleep(0.05)
Quartz.CGEventPost(Quartz.kCGHIDEventTap, ku)
print("已发 ESC（菜单应已关闭）", flush=True)
