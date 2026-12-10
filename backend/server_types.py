from typing import TypedDict

type CpuUsage = float | None

class Server(TypedDict):
    name: str
    cpu_usage: CpuUsage