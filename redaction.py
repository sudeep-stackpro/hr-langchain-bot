import scrubadub
from agent import agent_executor

scrubber = scrubadub.Scrubber()
scrubber.remove_detector(scrubadub.detectors.EmailDetector)


def sanitize_text(query: str) -> str:
    cleaned_text = scrubber.clean(query)
    return agent_executor.invoke({"input": cleaned_text})
