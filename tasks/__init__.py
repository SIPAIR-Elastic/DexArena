"""Import every task module so that all environment ids are registered."""
import warnings
from importlib import import_module
from pkgutil import iter_modules

# The simulator build the released demonstrations were recorded and replay-checked with.
RECORDED_SIMULATOR: dict[str, str] = {"sapien": "3.0.3", "physx": "105.1-physx-5.3.1.patch0"}


def _check_simulator() -> None:
    import sapien

    installed = {"sapien": sapien.__version__, "physx": sapien.physx.version()}
    if installed != RECORDED_SIMULATOR:
        warnings.warn(
            f"DexArena demonstrations were recorded with SAPIEN {RECORDED_SIMULATOR['sapien']} "
            f"(PhysX {RECORDED_SIMULATOR['physx']}), but SAPIEN {installed['sapien']} "
            f"(PhysX {installed['physx']}) is installed. The physics engine differs, so replays and "
            "policy scores are not comparable with the released results; see the install section "
            "of docs/GETTING_STARTED.md.",
            RuntimeWarning,
            stacklevel=2,
        )


_check_simulator()

FAMILIES: tuple[str, ...] = (
    "cabinet_pouring",
    "drawer_plug",
    "furniture_assembly",
    "juice_preparation",
    "meal_preparation",
    "nut_bolt",
    "office_desk",
    "package_opening",
    "pipette_transfer",
    "table_cleaning",
)


def _import_task_modules() -> list[str]:
    names = []
    for family in FAMILIES:
        package = import_module(f"{__name__}.{family}")
        for info in iter_modules(package.__path__):
            if info.name.startswith("_"):
                continue
            import_module(f"{package.__name__}.{info.name}")
            names.append(f"{family}.{info.name}")
    return names


TASK_MODULES: tuple[str, ...] = tuple(_import_task_modules())
