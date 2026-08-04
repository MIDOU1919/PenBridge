import * as pointer from "./pointer.js";
import * as network from "./network.js";
import * as ui from "./ui.js";

network.onConnected(() => {
    ui.updateConnectionStatus("Connected");
});

network.onDisconnected(() => {
    ui.updateConnectionStatus("Disconnected");
});

const SERVER_URL = "ws://192.168.1.7:8765";
network.connect(SERVER_URL);
network.onReconnecting(() => {
    ui.updateConnectionStatus("Reconnecting...");
});

document.addEventListener("pointermove", (event) => {

    const packet = pointer.getPointerData(event);

    ui.updateUI(packet);

    network.sendPacket(packet);

});

