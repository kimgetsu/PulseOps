import json
from pathlib import Path

from server_types import Server
from server_metrics import get_cpu_status, get_overloaded_servers

def main() -> None:
    project_name = 'PulseOps'

    current_file = Path(__file__)
    directory = current_file.parent
    servers_list_path = directory / 'servers.json'

    try:
        with open(servers_list_path, 'r', encoding='utf-8') as file:
            servers: list[Server] = json.load(file)
    except FileNotFoundError:
        print('Файл servers.json не найден')
        return
    except PermissionError:
        print('Нет доступа к файлу servers.json')
        return
    except json.JSONDecodeError:
        print('Некорректный формат JSON в файле servers.json')
        return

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