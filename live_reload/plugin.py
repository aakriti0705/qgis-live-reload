# -*- coding: utf-8 -*-
"""Main plugin module for Live Project Reloader."""

import os

from qgis.core import Qgis, QgsProject
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QColor, QIcon, QPainter, QPixmap
from qgis.PyQt.QtWidgets import QAction


class LiveReloaderPlugin:
    """QGIS plugin that force-reloads the active project from disk."""

    MENU_NAME = "&Project Reloader"
    MESSAGE_TITLE = "Project Reloader"

    def __init__(self, iface):
        """Store a reference to the QGIS interface."""
        self.iface = iface
        self.action = None

    def initGui(self):
        """Register the toolbar icon and menu entry in QGIS."""
        icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
        if os.path.exists(icon_path):
            icon = QIcon(icon_path)
        else:
            icon = self._create_fallback_icon()

        self.action = QAction(
            icon,
            "Reload Project from Disk (Discard Unsaved)",
            self.iface.mainWindow(),
        )
        self.action.setToolTip(
            "Force reload the current project from disk, discarding any "
            "unsaved changes without prompts."
        )
        self.action.triggered.connect(self.reload_project)

        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu(self.MENU_NAME, self.action)

    def unload(self):
        """Remove the toolbar icon and menu entry from QGIS."""
        if self.action is not None:
            self.iface.removeToolBarIcon(self.action)
            self.iface.removePluginMenu(self.MENU_NAME, self.action)
            self.action = None

    def reload_project(self):
        """Discard unsaved changes and reload the active project from disk."""
        project = QgsProject.instance()
        project_path = project.fileName()

        if not project_path or not os.path.exists(project_path):
            self.iface.messageBar().pushMessage(
                self.MESSAGE_TITLE,
                "No saved project file found on disk to reload.",
                level=Qgis.Warning,
                duration=4,
            )
            return

        # Suppress save prompt by clearing the dirty/modified flag.
        project.setDirty(False)

        # Pass False positionally for PyQGIS compatibility.
        self.iface.newProject(False)
        loaded = self.iface.addProject(project_path)

        if loaded:
            self.iface.messageBar().pushMessage(
                self.MESSAGE_TITLE,
                f"Successfully reloaded: {os.path.basename(project_path)}",
                level=Qgis.Success,
                duration=3,
            )
        else:
            self.iface.messageBar().pushMessage(
                self.MESSAGE_TITLE,
                f"Failed to reload project: {os.path.basename(project_path)}",
                level=Qgis.Critical,
                duration=5,
            )

    def _create_fallback_icon(self):
        """Build a simple in-memory icon if icon.png is missing."""
        pixmap = QPixmap(32, 32)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QColor(41, 128, 185))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(2, 2, 28, 28)
        painter.end()
        return QIcon(pixmap)
