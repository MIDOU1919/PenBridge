import threading
import renderer
import network

network_thread = threading.Thread(target=network.run,daemon=True)

network_thread.start()

renderer.run()