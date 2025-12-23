from datetime import datetime, timedelta

class DateTimeUtils:
    
    @staticmethod
    def get_current_timestamp() -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def get_future_date(days: int) -> str:
        return (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")

    @staticmethod
    def get_past_date(days: int) -> str:
        return (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
