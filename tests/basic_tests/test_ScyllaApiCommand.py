from pprint import PrettyPrinter
from unittest.mock import Mock

import pytest
from requests import Response

from scylla_api_client.api import ScyllaApiCommand


def test_command():
    command = ScyllaApiCommand(module_name="module1", command_name="command1",
                               host="localhost", port="10000")
    assert command.module_name == "module1"
    assert command.name == "command1"
    assert len(command.methods) == 0


@pytest.mark.parametrize("status, body, expected", [
    (200, b"", ""),
    (200, b" \r\n", ""),
    (204, b"", ""),
    (200, b'{"ok": true}', "{'ok': True}\n"),
    (400, b'{"error": "bad tag"}', "{'error': 'bad tag'}\n"),
])
def test_pretty_print_post_response(status, body, expected, capsys):
    response = Response()
    response.status_code = status
    response._content = body
    client = Mock()
    client.dispatch_rest_method.return_value = response
    method = ScyllaApiCommand.Method(client, kind=ScyllaApiCommand.Method.POST)

    method.invoke("/storage_service/snapshots", {}, pretty_printer=PrettyPrinter())

    assert capsys.readouterr().out == expected
