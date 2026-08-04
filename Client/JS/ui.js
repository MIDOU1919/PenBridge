export function updateUI(packet) {

    document.getElementById("pointerType").textContent =
        packet.type;

    document.getElementById("coordinates").textContent =
        packet.x;

    document.getElementById("coordinatesY").textContent =
        packet.y;

    document.getElementById("pressure").textContent =
        packet.pressure.toFixed(2);

    document.getElementById("buttonState").textContent =
        `${packet.buttons}`;

}
export function updateConnectionStatus(status) {
    document.getElementById("connectionStatus").textContent = status;
}