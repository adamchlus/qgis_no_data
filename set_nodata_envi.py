from qgis.core import QgsProject, QgsRasterRange, QgsMapLayer
from qgis.utils import iface
from PyQt5.QtWidgets import QAction
from osgeo import gdal

class SetNoDataENVIPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None

    def initGui(self):
        self.action = QAction("-9999 NoData", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu("Set -9999 NoData ENVI", self.action)
        self.iface.addToolBarIcon(self.action)

    def unload(self):
        self.iface.removePluginMenu("Set -9999 NoData ENVI", self.action)
        self.iface.removeToolBarIcon(self.action)

    def run(self):
        nodata_val = -9999
        updated_layers = 0

        for layer in QgsProject.instance().mapLayers().values():
            if layer.type() == QgsMapLayer.RasterLayer:
                provider = layer.dataProvider()
                src = provider.dataSourceUri()
                ds = gdal.Open(src)
                drv_name = ds.GetDriver().ShortName if ds else "Unknown"
                print(f"Layer: {layer.name()} | Provider: {provider.name()} | Driver: {drv_name}")

                if drv_name.lower() == "envi":
                    set_any = False
                    for band in range(1, provider.bandCount() + 1):
                        existing = provider.userNoDataValues(band)
                        if not existing:
                            nodata_range = QgsRasterRange(nodata_val, nodata_val)
                            provider.setUserNoDataValue(band, [nodata_range])
                            provider.setUseSourceNoDataValue(band, True)
                            set_any = True
                    if set_any:
                        updated_layers += 1
                        print(f"Set NoData = {nodata_val} for all bands in: {layer.name()}")
                    layer.triggerRepaint()
                else:
                    print(f"Skipped non-ENVI raster: {layer.name()}")
            else:
                print(f"Skipped non-raster layer: {layer.name()}")

        self.iface.messageBar().pushInfo(
            "Set NoData ENVI",
            f"Applied NoData = {nodata_val} to {updated_layers} ENVI raster layer(s)."
        )
