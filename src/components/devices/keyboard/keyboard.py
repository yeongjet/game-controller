from serial import Serial
from config import config

serial = Serial(config.device.mouse.port, config.device.mouse.baud_rate)

# 帧头 头标志 命令码 低延时字节 高延时字节 数据包
# 1B   1B    1B     1B        1B        8B
# 0x57 0x01  0x11   delay[0]  delay[1]  data

# 数据包
# 功能键  0x00  keycode1 keycode2 keycode3 keycode4 keycode5 keycode6
# 1B     1B     1B       1B       1B       1B       1B       1B

# 随机延时 (最小值，最大值)（单位：毫秒）
delay = (20,80)

class Keyboard:
    def press(self, first_key_code: int, second_key_code: int = None):
        key_codes = []
        if second_key_code:
            key_codes = [first_key_code, 0x00, second_key_code, 0x00, 0x00, 0x00, 0x00, 0x00]
        else:
            key_codes = [0x00, 0x00, first_key_code, 0x00, 0x00, 0x00, 0x00, 0x00]
        data = [0x57, 0x01, 0x11, delay[0], delay[1]] + key_codes
        SerialPort.send(data)

keyboard = Keyboard()