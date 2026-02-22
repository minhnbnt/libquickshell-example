#!/usr/bin/env python3

import sys
import os

from PySide6.QtCore import QObject, Property, QTimer, Signal, QTime
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine, qmlRegisterType

PLUGIN_PATH = os.path.abspath("./build/qml_modules/")  # CHANGE ME


class Clock(QObject):
    timeChanged = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._time = QTime.currentTime().toString("hh:mm:ss")
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

    @Property(str, notify=timeChanged)
    def currentTime(self):
        return self._time

    def update_time(self):
        self._time = QTime.currentTime().toString("hh:mm:ss")
        self.timeChanged.emit()


def main():
    qmlRegisterType(Clock, "PyModule", 1, 0, "Clock")

    app = QGuiApplication(sys.argv)

    engine = QQmlApplicationEngine()

    engine.addImportPath(PLUGIN_PATH)
    engine.load("shell.qml")

    if not engine.rootObjects():
        return 1

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
