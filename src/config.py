import os
import tomllib

config_path = os.path.join(os.path.dirname(__file__), "..", "config.toml")

class GameConfig:
    def __init__(self, name, url):
        self.name = name
        self.url = url

class ScreenConfig:
    def __init__(self, games):
        self.games = games

class MouseConfig:
    def __init__(self, port, baud_rate):
        self.port = port
        self.baud_rate = baud_rate

class KeyboardConfig:
    def __init__(self, port, baud_rate):
        self.port = port
        self.baud_rate = baud_rate

class DeviceConfig:
    def __init__(self, screen: ScreenConfig, mouse: MouseConfig, keyboard: KeyboardConfig):
        self.screen = screen
        self.mouse = mouse
        self.keyboard = keyboard

class Config:
    def __init__(self, device: DeviceConfig):
        self.device = device

def load_config(config_path):
    with open(config_path, "rb") as f:
        raw = tomllib.load(f)
    screen = ScreenConfig(
        games=[GameConfig(game["name"], game["url"]) for game in raw["device"]["screen"].get("games", [])]
    )
    mouse = MouseConfig(
        port=raw["device"]["mouse"].get("port", ""),
        baud_rate=raw["device"]["mouse"].get("baud_rate", 0)
    )
    keyboard = KeyboardConfig(
        port=raw["device"]["keyboard"].get("port", ""),
        baud_rate=raw["device"]["keyboard"].get("baud_rate", 0)
    )
    device = DeviceConfig(screen, mouse, keyboard)
    return Config(device)

config: Config = load_config(config_path)
