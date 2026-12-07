import os
from typing import Any

import pythoncom
import win32com.client
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Alaamri AutoCAD MCP")


def _acad():
    pythoncom.CoInitialize()
    try:
        return win32com.client.GetActiveObject("AutoCAD.Application")
    except Exception as exc:
        raise RuntimeError("AutoCAD is not running or no active COM session is available.") from exc


@mcp.tool()
def alaamri_autocad_status() -> dict[str, Any]:
    """Check whether AutoCAD is running and return the active drawing name."""
    app = _acad()
    doc = app.ActiveDocument
    return {"connected": True, "application": "AutoCAD", "drawing": doc.Name}


@mcp.tool()
def alaamri_autocad_layers() -> list[dict[str, Any]]:
    """List layers in the active AutoCAD drawing."""
    doc = _acad().ActiveDocument
    return [{"name": layer.Name, "color": layer.Color, "on": bool(layer.LayerOn)} for layer in doc.Layers]


@mcp.tool()
def alaamri_autocad_draw_line(x1: float, y1: float, x2: float, y2: float, layer: str = "0") -> dict[str, Any]:
    """Draw one line in the active drawing. Coordinates are in drawing units."""
    doc = _acad().ActiveDocument
    line = doc.ModelSpace.AddLine((float(x1), float(y1), 0.0), (float(x2), float(y2), 0.0))
    line.Layer = layer
    return {"created": True, "handle": line.Handle, "layer": layer}


@mcp.tool()
def alaamri_autocad_export_entities() -> list[dict[str, Any]]:
    """Return basic metadata for entities in model space."""
    doc = _acad().ActiveDocument
    result = []
    for entity in doc.ModelSpace:
        result.append({"handle": entity.Handle, "type": entity.ObjectName, "layer": entity.Layer})
    return result


if __name__ == "__main__":
    transport = os.getenv("MCP_TRANSPORT", "stdio").lower()
    if transport not in {"stdio", "streamable-http"}:
        raise SystemExit("MCP_TRANSPORT must be 'stdio' or 'streamable-http'")
    mcp.run(transport=transport)
