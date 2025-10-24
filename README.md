# Set -9999 NoData ENVI Plugin

This QGIS plugin sets a **NoData value of -9999** for all **ENVI raster layers** in the current project that do not already have a user-defined NoData value. It runs from the QGIS toolbar or Plugins menu with a single click and logs actions in the QGIS Python Console and Message Bar.

## Features
- Detects **ENVI rasters** using the GDAL driver name.  
- Applies **NoData = -9999** only if none exists.  
- Skips non-ENVI rasters and non-raster layers.  
- Adds a toolbar button and plugin menu entry.  
- Displays a summary in the QGIS Message Bar after execution.

## Installation
1. Download the ZIP file **`set_nodata_envi.zip`** from this repository.  
2. In QGIS, open **Plugins → Manage and Install Plugins → Install from ZIP**.  
3. Choose the downloaded ZIP file and click **Install Plugin**.  
4. After installation, the plugin appears as a toolbar button labeled **“-9999 NoData”** and in the menu under **Plugins → Set -9999 NoData ENVI**.

## Usage
1. Open a QGIS project containing ENVI raster layers.  
2. Click the **“-9999 NoData”** button or go to **Plugins → Set -9999 NoData ENVI**.  
3. The plugin loops through all layers, detects ENVI rasters, and sets `NoData = -9999` for all bands missing a NoData value.  
4. When finished, a message appears in the QGIS Message Bar summarizing how many ENVI layers were updated.  
5. Detailed output (layer names, drivers, etc.) is printed in the QGIS Python Console.
