let socket = null;
let serverURL = "";
let shouldReconnect = true;

let connectedCallback = () => {};
let disconnectedCallback = () => {};
let reconnectingCallback = () => {};
const RECONNECT_INTERVAL = 2000; // 2 seconds

export function onConnected(callback) {
    connectedCallback = callback;
}


export function onDisconnected(callback) {
    disconnectedCallback = callback;
}


export function connect(url) {
    shouldReconnect = true;

    if (socket && socket.readyState !== WebSocket.CLOSED) {
    return;
    }

    serverURL = url;

    socket = new WebSocket(url);

    socket.onerror = (event) => {
    console.error("WebSocket error:", event);
    };

    socket.onopen = () => {
        connectedCallback();
    };
    socket.onclose = () => {
        reconnectingCallback();
        disconnectedCallback();

        if (shouldReconnect) {
            setTimeout(() => {connect(serverURL);} ,RECONNECT_INTERVAL );
        }

    };
    
}

export function sendPacket(packet) {

    if (socket && socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify(packet));
    }

}

export function disconnect() {

    shouldReconnect = false;

    if (socket) {
        socket.close();
    }

}

export function onReconnecting(callback) {
    reconnectingCallback = callback;
}