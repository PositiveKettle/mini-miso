import QtQuick

SpriteSequence {
    id: miso

    width: 100
    height: 100

    running: true
    interpolate: false

    Sprite {
        name: "miso_idle"
        source: "../assets/miso_sprite_sheet.png"

        // specifications
        frameWidth: 2048
        frameHeight: 2048
        frameCount: 3
        frameRate: 8
    }
}