import pytest
from unittest.mock import patch
from watchdog.monitor import send_alert, last_alert_times


@pytest.fixture(autouse=True)
def reset_alert_state():
    """Clears the cooldown tracking state before every single test."""
    last_alert_times.clear()


@patch("watchdog.monitor.DISCORD_WEBHOOK_URL", "https://discord.com/api/webhooks/mock_url")
def test_send_alert_fires_webhook_successfully():
    """Verify that an unthrottled alert sends a POST request to Discord."""
    with patch("watchdog.monitor.requests.post") as mock_post:
        mock_post.return_value.status_code = 204

        send_alert("CPU", 92.0, 80.0)

        assert mock_post.call_count == 1


@patch("watchdog.monitor.DISCORD_WEBHOOK_URL", "https://discord.com/api/webhooks/mock_url")
def test_send_alert_cooldown_throttling():
    """Verify that a second alert for the same resource is throttled during cooldown."""
    with patch("watchdog.monitor.requests.post") as mock_post:
        mock_post.return_value.status_code = 204

        # First alert: Should trigger request
        send_alert("CPU", 95.0, 80.0)
        assert mock_post.call_count == 1

        # Second alert immediately after: Should be throttled
        send_alert("CPU", 98.0, 80.0)
        assert mock_post.call_count == 1