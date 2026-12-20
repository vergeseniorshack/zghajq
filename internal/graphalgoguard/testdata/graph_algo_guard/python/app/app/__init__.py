# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .main import Service
from .shapes import *

__all__ = ["Service", "tracked_dependency", "_handle"]
_handle = Service.handle
