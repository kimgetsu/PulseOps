from server_types import CpuUsage, Server

def get_cpu_status(usage_percent: CpuUsage) -> str:
    if usage_percent is None:
        return 'Оценка нагрузки недоступна'

    if usage_percent < 0 or usage_percent > 100:
        raise ValueError('Загрузка CPU должна быть от 0 до 100%')

    if usage_percent >= 95:
        return 'Критическая нагрузка'

    if usage_percent >= 80:
        return 'Высокая нагрузка'

    return 'Нагрузка в норме'

def get_overloaded_servers(server_list: list[Server]) -> list[Server]:
    return [
        server
        for server in server_list
        if server['cpu_usage'] is not None and 80 <= server['cpu_usage'] <= 100
    ]