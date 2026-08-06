import threading
import cursor
import network

network_thread = threading.Thread(target=network.run,daemon=True)

network_thread.start()

cursor.run()