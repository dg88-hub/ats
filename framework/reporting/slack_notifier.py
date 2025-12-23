"""
Slack notification integration for test results.

This module provides real-time test execution notifications to Slack channels,
enabling immediate visibility into test results for the team.

Example:
    >>> from framework.reporting.slack_notifier import slack_notifier
    >>> slack_notifier.send_test_summary(passed=45, failed=2, skipped=1)
"""

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import os
from typing import Dict, Any
from framework.utilities.logger import log


class SlackNotifier:
    """
    Slack notification handler for test execution events.
    
    Sends formatted messages to Slack channels with test results,
    failures, and execution summaries.
    
    Attributes:
        client: Slack WebClient instance
        channel: Default Slack channel for notifications
    """

    def __init__(self, token: str = None, channel: str = "#qa-automation"):
        """
        Initialize Slack notifier.
        
        Args:
            token: Slack Bot Token (if None, reads from SLACK_BOT_TOKEN env var)
            channel: Default channel for notifications
        """
        self.token = token or os.getenv('SLACK_BOT_TOKEN')
        self.channel = channel
        
        if self.token:
            self.client = WebClient(token=self.token)
        else:
            log.warning("SLACK_BOT_TOKEN not configured, notifications disabled")
            self.client = None

    def send_message(self, message: str, channel: str = None) -> bool:
        """
        Send a simple text message to Slack.
        
        Args:
            message: Message text to send
            channel: Slack channel (uses default if None)
            
        Returns:
            True if message sent successfully, False otherwise
        """
        if not self.client:
            log.debug(f"Slack message (not sent): {message}")
            return False

        try:
            response = self.client.chat_postMessage(
                channel=channel or self.channel,
                text=message
            )
            log.info(f"Slack message sent to {channel or self.channel}")
            return True
        except SlackApiError as e:
            log.error(f"Failed to send Slack message: {e.response['error']}")
            return False

    def send_test_summary(self, passed: int, failed: int, skipped: int, 
                         duration: float = None, environment: str = "QA") -> bool:
        """
        Send formatted test execution summary.
        
        Args:
            passed: Number of passed tests
            failed: Number of failed tests
            skipped: Number of skipped tests
            duration: Total execution time in seconds
            environment: Test environment name
            
        Returns:
            True if sent successfully
            
        Example:
            >>> slack_notifier.send_test_summary(45, 2, 1, 120.5, "Staging")
        """
        total = passed + failed + skipped
        pass_rate = (passed / total * 100) if total > 0 else 0
        
        # Choose emoji based on results
        emoji = "✅" if failed == 0 else "⚠️" if pass_rate > 80 else "❌"
        
        message = f"""
{emoji} *Test Execution Summary - {environment}*

Total Tests: {total}
✅ Passed: {passed}
❌ Failed: {failed}
⏭️ Skipped: {skipped}
📊 Pass Rate: {pass_rate:.1f}%
"""
        
        if duration:
            minutes = int(duration // 60)
            seconds = int(duration % 60)
            message += f"⏱️ Duration: {minutes}m {seconds}s\n"

        return self.send_message(message)

    def send_failure_alert(self, test_name: str, error_message: str, 
                          screenshot_url: str = None) -> bool:
        """
        Send critical failure alert.
        
        Args:
            test_name: Name of failed test
            error_message: Error/exception message
            screenshot_url: Optional URL to screenshot
            
        Returns:
            True if sent successfully
        """
        message = f"""
🚨 *Test Failure Alert*

*Test:* `{test_name}`
*Error:* {error_message}
"""
        
        if screenshot_url:
            message += f"\n*Screenshot:* {screenshot_url}"
        
        return self.send_message(message)


# Global singleton instance
slack_notifier = SlackNotifier()

__all__ = ['SlackNotifier', 'slack_notifier']
