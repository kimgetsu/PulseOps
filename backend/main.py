from typing import TypedDict

type CpuUsage = float | None

class Server(TypedDict):
    name: str
    cpu_usage: CpuUsage

project_name = 'PulseOps'

servers: list[Server] = [
    {'name': 'Сервер-1', 'cpu_usage': 52},
    {'name': 'Сервер-2', 'cpu_usage': 97},
    {'name': 'Сервер-3', 'cpu_usage': None},
]

def get_cpu_status(usage_percent: CpuUsage) -> str:
    if usage_percent is None:
        return 'Оценка нагрузки недоступна'

    if usage_percent >= 95:
        return 'Критическая нагрузка'

    if usage_percent >= 80:
        return 'Высокая нагрузка'

    return 'Нагрузка в норме'

def get_overloaded_servers(server_list: list[Server]) -> list[Server]:
    return [
        server
        for server in server_list
        if server['cpu_usage'] is not None and server['cpu_usage'] >= 80
    ]

print(project_name)

for server in servers:
    print(server['name'])

    if server['cpu_usage'] is None:
        print('Загрузка CPU: нет данных')
    else:
        print(f'Загрузка CPU: {server["cpu_usage"]}%')

    print(get_cpu_status(server['cpu_usage']))

    print()

filtered_servers = get_overloaded_servers(servers)

for server in filtered_servers:
    print(server['name'])
