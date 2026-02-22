import PyModule
import QtQuick // for Text
import Quickshell // for PanelWindow

PanelWindow {
    implicitHeight: 30

    anchors {
        top: true
        left: true
        right: true
    }

    Clock {
        id: clock
    }

    Text {
        // center the bar in its parent component (the window)
        anchors.centerIn: parent
        text: clock.currentTime
    }

}
