import socket
import ctypes
import numpy as np
from config import config
from PIL import Image
import logging

logger = logging.getLogger(__name__)

ctypes.windll.shcore.SetProcessDpiAwareness(2)

class Screen:
    def __init__(self, index, url):
        self.index = index
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.settimeout(10)
        host, port = url.split(":")
        self.socket.connect((host, int(port)))
        self.capture_screen_command = f"capture_screen {index}"
        self.get_screen_info_command = f"get_screen_info {index}"
        (self.width, self.height) = self._get_infos()
        self.buffer_size = self.width * self.height * 3

    def _request(self, command):
        self.socket.sendall(command.encode())
        try:
            response = self.socket.recv(1024)
            return response.decode()
        except (TimeoutError, socket.timeout):
            logger.error("timeout, retrying...")
            return self._request(command)
    
    def _get_infos(self):
        response = self._request(self.get_screen_info_command)
        parts = response.strip().split()
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            width, height = int(parts[0]), int(parts[1])
            return (width, height)
        else:
            logger.error(f"invalid response: {response}")
            return (0, 0)
        
    def _parse_capture_response(self, res: str):
        parts = res.strip().split()
        nums = []
        for p in parts[:3]:
            try:
                nums.append(int(p))
            except ValueError:
                logger.error(f"unexpected capture response format: {res}")
                return None, None, None
        if len(nums) == 3:
            code, mouse_x, mouse_y = nums
            return code, mouse_x, mouse_y
        logger.error(f"unexpected capture response format: {res}")
        return None, None, None
    
    def capture(self):
        res = self._request(self.capture_screen_command)
        print(f"capture() - response: {res}") 
        code, mouse_x, mouse_y = self._parse_capture_response(res)
        handle, ptr, used_name = open_shared_memory(str(self.index), self.buffer_size)
        frame_bytes = ctypes.string_at(ptr, self.buffer_size)
        img = np.frombuffer(frame_bytes, dtype=np.uint8)
        img = img.reshape((self.height, self.width, 3))
        img = img[..., ::-1]
        img = Image.fromarray(img)
        return (img, (mouse_x, mouse_y))

    def close(self):
        logger.info("closing socket and exiting...")
        self.socket.shutdown(socket.SHUT_RDWR)
        self.socket.close()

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

nishuihan_screen: Screen = None
for index, game in enumerate(config.device.screen.games):
    logger.info(f"index[{index}]: {game.name}, url: {game.url}")
    if game.name == "nishuihan":
        nishuihan_screen = Screen(index, game.url)
