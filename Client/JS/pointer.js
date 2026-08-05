export function getPointerData(event) {

    return Object.freeze({

        version: 1,
        device: "browser",

        type: event.pointerType,

        x: event.clientX / window.innerWidth,
        y: event.clientY / window.innerHeight,

        pressure: event.pressure,

        buttons: event.buttons,

        timestamp: Date.now()

    });

}