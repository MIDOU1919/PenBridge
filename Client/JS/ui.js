const canvas = document.getElementById("surface");
const ctx = canvas.getContext("2d");

function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
window.addEventListener("resize", resize);
resize();

let last = null;

export function updateUI(packet) {
    const x = packet.x * canvas.width;
    const y = packet.y * canvas.height;
    if (packet.buttons === 1 && last) {
        ctx.strokeStyle = "#ffffff";
        ctx.lineCap = "round";
        ctx.lineWidth = 2 + packet.pressure * 8;
        ctx.beginPath();
        ctx.moveTo(last.x, last.y);
        ctx.lineTo(x, y);
        ctx.stroke();
    }
    last = packet.buttons === 1 ? { x, y } : null;
}

export function updateConnectionStatus(status) {
    document.getElementById("connectionStatus").textContent = status;
    const box = document.getElementById("status");
    box.className = "status " + (status === "Connected" ? "connected"
        : status === "Reconnecting..." ? "connecting" : "");
}

export function clearCanvas() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    last = null;
}