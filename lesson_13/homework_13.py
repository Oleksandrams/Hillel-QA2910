import unittest
from lesson_13.homework_13_source import (
    log_event
)
import logging

print(logging.getLogger().handlers)

username = "Ivan"

class TestLogEvent(unittest.TestCase):

    def test_success_status(self):
        log_event(username, "success")
        with open("login_system.log", "r") as file:
            content = file.read()

        self.assertIn(
            f"Login event - Username: {username}, Status: success",
            content
        )

    def test_expired_status(self):
        log_event(username, "expired")
        with open("login_system.log", "r") as file:
            content = file.read()

        self.assertIn(
            f"Login event - Username: {username}, Status: expired",
            content
        )

    def test_failed_status(self):
        log_event(username, "failed")
        with open("login_system.log", "r") as file:
            content = file.read()

        self.assertIn(
            f"Login event - Username: {username}, Status: failed",
            content
        )


if __name__ == "__main__":
    unittest.main()