import io
from unittest.mock import patch

import pytest
import requests

from pynormanshutters import Client, login


@pytest.fixture
def make_response():
    """Build a real requests.Response with the given JSON body, as the hub would send it."""

    def make(content=b"{}"):
        response = requests.Response()
        response.status_code = 200
        response.raw = io.BytesIO(content)
        return response

    return make


@pytest.fixture
def session_post():
    with patch("requests.Session.post", autospec=True) as post:
        yield post


@pytest.mark.parametrize(
    "method, url",
    [
        pytest.param(Client.get_window_info, "http://192.168.1.100/cgi-bin/cgi/getWindowInfo", id="window-info"),
        pytest.param(Client.get_room_info, "http://192.168.1.100/cgi-bin/cgi/getRoomInfo", id="room-info"),
        pytest.param(Client.get_scene_info, "http://192.168.1.100/cgi-bin/cgi/getSceneInfo", id="scene-info"),
        pytest.param(Client.get_schedule_info, "http://192.168.1.100/cgi-bin/cgi/getScheduleInfo", id="schedule-info"),
    ],
)
def test_info_methods_post_to_their_endpoint_and_return_json(method, url, session_post, make_response):
    session_post.return_value = make_response(b'{"data": [{"Id": 1, "Name": "Living Room"}]}')
    client = Client("192.168.1.100", "token")

    result = method(client)

    session_post.assert_called_once_with(
        client.session,
        url,
        headers={"Content-Type": "application/json"},
    )
    assert result == {"data": [{"Id": 1, "Name": "Living Room"}]}


@pytest.mark.parametrize(
    "command, body",
    [
        pytest.param(lambda c: c.fullclose(), {"type": "fullclose", "action": 1}, id="fullclose"),
        pytest.param(lambda c: c.fullopen(), {"type": "fullopen", "action": 1}, id="fullopen"),
        pytest.param(lambda c: c.open_window(42), {"type": "fullopen", "action": 4, "id": 42}, id="open-window"),
        pytest.param(lambda c: c.close_window(42), {"type": "fullclose", "action": 4, "id": 42}, id="close-window"),
        pytest.param(
            lambda c: c.set_window_position(42, 20),
            {"type": "window", "action": 1, "id": 42, "position": 20},
            id="set-window-position",
        ),
    ],
)
def test_commands_post_body_to_remote_control_and_return_json(command, body, session_post, make_response):
    session_post.return_value = make_response(b'{"result": "ok"}')
    client = Client("192.168.1.100", "token")

    result = command(client)

    session_post.assert_called_once_with(
        client.session,
        "http://192.168.1.100/cgi-bin/cgi/RemoteControl",
        headers={"Content-Type": "application/json"},
        json=body,
    )
    assert result == {"result": "ok"}


def test_login_posts_default_password_and_returns_client_with_session_cookie(make_response):
    response = make_response()
    response.cookies.set("Session", "session-abc")

    with patch("requests.post", autospec=True, return_value=response) as post:
        client = login("192.168.1.50")

    post.assert_called_once_with(
        "http://192.168.1.50/cgi-bin/cgi/GatewayLogin",
        headers={"Content-Type": "application/json"},
        json={"password": "123456789", "app_version": "2.11.21"},
    )
    assert client.addr == "192.168.1.50"
    assert client.session.cookies.get("Session") == "session-abc"
