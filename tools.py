import math
from datetime import date

from langchain_core.tools import tool

MAX_CHARS = 600


def clip(text: str, limit: int = MAX_CHARS) -> str:
    text = str(text)
    return text if len(text) <= limit else text[:limit] + " ...(cut)"


@tool
def days_until_deadline(deadline: str) -> str:
    """Calculate how many days remain until a deadline written as YYYY-MM-DD."""
    try:
        target = date.fromisoformat(deadline)
    except ValueError:
        return "Please enter the deadline as YYYY-MM-DD."

    difference = (target - date.today()).days
    if difference < 0:
        return f"The deadline passed {abs(difference)} day(s) ago."
    if difference == 0:
        return "The deadline is today."
    return f"{difference} day(s) remain until the deadline."


@tool
def study_hours(topics: str, hours_per_topic: float) -> str:
    """Estimate total study time for comma-separated topics at a chosen hourly rate."""
    topic_list = [topic.strip() for topic in topics.split(",") if topic.strip()]
    if not topic_list:
        return "Please provide at least one topic."
    if not math.isfinite(hours_per_topic) or hours_per_topic <= 0:
        return "Hours per topic must be a positive number."

    total = len(topic_list) * hours_per_topic
    names = ", ".join(topic_list)
    return clip(
        f"Plan for {len(topic_list)} topic(s) ({names}): "
        f"{total:g} study hour(s) total at {hours_per_topic:g} hour(s) per topic."
    )


TOOLS = [days_until_deadline, study_hours]
