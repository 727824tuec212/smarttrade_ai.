class EventAgent:
    def __init__(self):
        self.event_keywords = [
            "merger",
            "acquisition",
            "crash",
            "profit",
            "loss",
            "scandal",
            "lawsuit",
            "bankruptcy",
            "growth",
            "decline"
        ]

    def analyze(self, text):
        detected_events = []

        for keyword in self.event_keywords:
            if keyword in text:
                detected_events.append(keyword)

        if detected_events:
            return {
                "event_detected": True,
                "events": detected_events,
                "impact": "Market may react based on detected financial events."
            }
        else:
            return {
                "event_detected": False,
                "events": [],
                "impact": "No major financial events detected."
            }
        