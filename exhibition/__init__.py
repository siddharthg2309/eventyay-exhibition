__version__ = "1.0.0"

try:
    from .apps import ExhibitorApp

    PretixPluginMeta = ExhibitorApp.EventyayPluginMeta
except ImportError:
    pass
