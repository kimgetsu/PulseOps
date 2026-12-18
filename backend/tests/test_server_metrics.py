from server_metrics import get_cpu_status, get_overloaded_servers
import pytest

from server_types import Server

@pytest.mark.parametrize(
    'usage_percent, expected_status', 
    [
        (None, 'Оценка нагрузки недоступна'),
        (0, 'Нагрузка в норме'),
        (79.9, 'Нагрузка в норме'),
        (80, 'Высокая нагрузка'),
        (94.9, 'Высокая нагрузка'),
        (95, 'Критическая нагрузка'),
        (100, 'Критическая нагрузка'),
    ]
)
def test_get_cpu_status(usage_percent, expected_status):
    result = get_cpu_status(usage_percent)

    assert result == expected_status


@pytest.mark.parametrize('usage_percent', [-1, 101, -0.1, 100.1])
def test_cpu_usage_out_of_range(usage_percent):
    with pytest.raises(ValueError):
        get_cpu_status(usage_percent)


def test_get_overloaded_servers_mixed_list():
    servers: list[Server] = [
        {'name': 'Сервер-1', 'cpu_usage': 52},
        {'name': 'Сервер-2', 'cpu_usage': 80},
        {'name': 'Сервер-3', 'cpu_usage': None},
        {'name': 'Сервер-4', 'cpu_usage': 97},
        {'name': 'Сервер-5', 'cpu_usage': 150},
        {'name': 'Сервер-6', 'cpu_usage': 100},
    ]

    expected = [
        {'name': 'Сервер-2', 'cpu_usage': 80},
        {'name': 'Сервер-4', 'cpu_usage': 97},
        {'name': 'Сервер-6', 'cpu_usage': 100},
    ]

    result = get_overloaded_servers(servers)

    assert result == expected

def test_get_overloaded_servers_empty_list():
    result = get_overloaded_servers([])

    assert result == []

def test_get_overloaded_servers_no_overload():
    servers: list[Server] = [
        {'name': 'Сервер-1', 'cpu_usage': 52},
        {'name': 'Сервер-2', 'cpu_usage': 13},
        {'name': 'Сервер-3', 'cpu_usage': 0},
    ]

    result = get_overloaded_servers(servers)

    assert result == []