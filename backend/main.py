from server_types import Server
from server_metrics import get_cpu_status, get_overloaded_servers

def main() -> None:
    project_name = 'PulseOps'

    servers: list[Server] = [
        {'name': 'Сервер-1', 'cpu_usage': 52},
        {'name': 'Сервер-2', 'cpu_usage': 97},
        {'name': 'Сервер-3', 'cpu_usage': None},
    ]

    print(project_name)

    for server in servers:
        print(server['name'])

        if server['cpu_usage'] is None:
            print('Загрузка CPU: нет данных')
        else:
            print(f'Загрузка CPU: {server["cpu_usage"]}%')

        try:
            print(get_cpu_status(server['cpu_usage']))
        except ValueError as error:
            print(f'Ошибка ({server["name"]}): {error}')

        print()

    filtered_servers = get_overloaded_servers(servers)

    for server in filtered_servers:
        print(server['name'])


if __name__ == '__main__':
    main()