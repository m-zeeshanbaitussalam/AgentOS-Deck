"""Cross-platform environment checker (AgentOS-Deck addition)."""

from __future__ import annotations

import json
import platform
import shutil
import sys

CHECK_BINARIES = ("python", "python3", "docker", "Xvfb", "openbox", "websockify", "wsl")


def run_doctor() -> dict[str, object]:
    tools = {name: (shutil.which(name) is not None) for name in CHECK_BINARIES}
    return {
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "tools": tools,
    }


if __name__ == "__main__":
    print(json.dumps(run_doctor(), indent=2))
