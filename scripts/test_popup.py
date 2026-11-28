#!/usr/bin/env python3
"""离线实验：逐个试 NSMenu 弹菜单 API。
判据：popUp* 是阻塞式模态调用——菜单真弹出会卡住直到 timeout 杀进程（exit=124/137）；
菜单被吞则立即返回并打印 "returned"。
用法：timeout 4 <python> scripts/test_popup.py <variant>
"""
import sys
import time
import AppKit
from AppKit import (NSApplication, NSMenu, NSMenuItem, NSMakePoint,
                   NSWindow, NSMakeRect)

app = NSApplication.sharedApplication()
app.setActivationPolicy_(AppKit.NSApplicationActivationPolicyAccessory)

menu = NSMenu.alloc().init()
menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("开始监控", None, ""))
menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("退出", None, "q"))

win = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
    NSMakeRect(400, 400, 200, 60), AppKit.NSWindowStyleMaskTitled,
    AppKit.NSBackingStoreBuffered, False)
win.makeKeyAndOrderFront_(None)
view = win.contentView()

which = sys.argv[1] if len(sys.argv) > 1 else "list"

print(f"=== 试 {which} ===", flush=True)
t0 = time.time()
try:
    if which == "pos_index0":
        menu.popUpMenuPositioningItem_atLocation_inView_(0, NSMakePoint(0, 0), view)
    elif which == "pos_neg1":
        menu.popUpMenuPositioningItem_atLocation_inView_(-1, NSMakePoint(0, 0), view)
    elif which == "ctx_event2":
        menu._popUpContextMenu_withEvent_forView_(None, view)
    elif which == "ctx_event3":
        menu._popUpContextMenu_withEvent_forView_(None, view, None)
    elif which == "menu_withEvent":
        menu._popUpMenuWithEvent_forView_(None, view)
    elif which == "menu_withContext":
        menu._popUpMenuWithContext_forView_(None, view)
    print(f"returned after {time.time()-t0:.2f}s (菜单可能被吞)", flush=True)
except Exception as e:
    print(f"{type(e).__name__}: {e}", flush=True)
