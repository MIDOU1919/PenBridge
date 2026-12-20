import * as pointer from "./pointer.js";
import * as network from "./network.js";
import * as ui from "./ui.js";

network.onConnected(() => {
    ui.updateConnectionStatus("Connected");
});

network.onDisconnected(() => {
    ui.updateConnectionStatus("Disconnected");
});

const SERVER_URL = "ws://192.168.1.24:8765";
network.connect(SERVER_URL);
network.onReconnecting(() => {
    ui.updateConnectionStatus("Reconnecting...");
});

document.addEventListener("pointerdown", (event) => {

    if (event.pointerType === "pen") {
        const packet = pointer.getPointerData(event);

        ui.updateUI(packet);
        network.sendPacket(packet);
    }

});


document.addEventListener("pointermove", (event) => {

    if (event.pointerType === "pen") {
        
        event.target.setPointerCapture(event.pointerId);

        const packet = pointer.getPointerData(event);

        ui.updateUI(packet);
        network.sendPacket(packet);

    }

});


document.addEventListener("pointerup", (event) => {

    if (event.pointerType === "pen") {

        const packet = pointer.getPointerData(event);

        ui.updateUI(packet);
        network.sendPacket(packet);

    }

});


document.addEventListener("pointercancel", (event) => {
    console.log("POINTER CANCEL", event);
});


document.getElementById("refreshBtn").addEventListener("click", () => {
    ui.clearCanvas();
    network.sendPacket({ type: "clear" });
});