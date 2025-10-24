def classFactory(iface):
    from .set_nodata_envi import SetNoDataENVIPlugin
    return SetNoDataENVIPlugin(iface)