import logging
from games.nishuihan.affairs import skip_plots, launch_game
from components.devices import screen


logging.basicConfig(
    filename='logs.log',
    filemode='w',
    level=logging.DEBUG,
    format='%(name)s - %(levelname)s - %(message)s'
    # format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logging.getLogger('PIL').setLevel(logging.ERROR)

# import sys
# skip_plots.execute()


launch_game.execute()

# try:
#     root.mainloop()
# except KeyboardInterrupt:
#     close()
# except Exception:
#     close()
# logging.basicConfig(level=logging.CRITICAL,  handlers=[
#         logging.FileHandler("debug.log"),
#         logging.StreamHandler()
#     ])
# logging.getLogger().addHandler(logging.StreamHandler(sys.stdout))

# logging.basicConfig(
#     level=logging.NOTSET,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     # handlers=[
#     #     logging.FileHandler("debug.log"),
#     #     logging.StreamHandler(sys.stdout)
#     # ]
# )

# while True:
#     shimen_task.execute()
