# -*- coding: utf-8 -*-
"""Live Project Reloader Plugin for QGIS."""


def classFactory(iface):
    """Instantiate and return the plugin class for QGIS."""
    from .plugin import LiveReloaderPlugin

    return LiveReloaderPlugin(iface)
