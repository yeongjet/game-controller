import socket
import ctypes
import numpy as np
import matplotlib.pyplot as plt
import time
import os
from datetime import datetime
import tkinter as tk
from PIL import Image, ImageTk

ctypes.windll.shcore.SetProcessDpiAwareness(2)

class ImageWindow:
    def __init__(self, root):
        self.root = root
        self.label = tk.Label(root)
        self.label.pack()
        self.image = None

    def update_image(self, pil_image):
        self.image = ImageTk.PhotoImage(pil_image)
        self.label.config(image=self.image)
        self.root.update_idletasks()

class Screen:
    def __init__(self, index, width, height):
        self.index = index
        self.width = width
        self.height = height
screen = Screen(index=0, width=1280, height=720)

def open_shared_memory(name, size, access=0x0004):
    k32 = ctypes.windll.kernel32
    k32.OpenFileMappingW.argtypes = [ctypes.wintypes.DWORD,
                                     ctypes.wintypes.BOOL,
                                     ctypes.wintypes.LPCWSTR]
    k32.OpenFileMappingW.restype  = ctypes.wintypes.HANDLE
    k32.MapViewOfFile.argtypes = [ctypes.wintypes.HANDLE,
                                  ctypes.wintypes.DWORD,
                                  ctypes.wintypes.DWORD,
                                  ctypes.wintypes.DWORD,
                                  ctypes.c_size_t]
    k32.MapViewOfFile.restype = ctypes.c_void_p
    handle = k32.OpenFileMappingW(access, False, ctypes.c_wchar_p(name))
    if handle:
        ptr = k32.MapViewOfFile(handle, access, 0, 0, size)
        if ptr:
            return handle, ptr, name
        else:
            k32.CloseHandle(handle)
    return None, None, None

def refresh(win):
    read_frame_command = f"capture_screen {screen.index}"
    s.sendall(read_frame_command.encode())
    try:
        s.recv(1024)
    except (TimeoutError, socket.timeout):
        print("timeout, retrying...")
        win.root.after(0, refresh, win)
    #print("received :", ack.decode())
    buffer_size = screen.width * screen.height * 3
    handle, ptr, used_name = open_shared_memory(str(screen.index), buffer_size)
    frame_bytes = ctypes.string_at(ptr, buffer_size)
    img = np.frombuffer(frame_bytes, dtype=np.uint8)
    img = img.reshape((screen.height, screen.width, 3))
    img = img[..., ::-1]  # BGR->RGB
    img = Image.fromarray(img)
    win.update_image(img)
    win.root.after(0, refresh, win)

def close():
    print("closing socket and exiting...")
    s.shutdown(socket.SHUT_RDWR)
    s.close()
    root.destroy()

s = None
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(10)  # 读写超时
s.connect(('192.168.1.2', 5613))

root = tk.Tk()
root.call('tk', 'scaling', 1.0)
win = ImageWindow(root)
root.update_idletasks()
refresh(win)

try:
    root.mainloop()
except KeyboardInterrupt:
    close()
except Exception:
    close()


# plt.imshow(img)
# plt.axis('off')
# plt.title("Shared Memory Frame")
# plt.show()


# out_dir="frames"
# os.makedirs(out_dir, exist_ok=True)
# ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
# path = os.path.join(out_dir, f"frame_{ts}.png")
# plt.imsave(path, img)