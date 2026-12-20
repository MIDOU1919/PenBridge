import threading
import MouseController
import network

network_thread = threading.Thread(target=network.run,daemon=True)

network_thread.start()

MouseController.run()