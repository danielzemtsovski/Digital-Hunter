from logger import log_event


class Validator:
    def __init__(self):
        self.fields = ["timestamp", "signal_id", "entity_id", "reported_lat",
                    "reported_lon", "signal_type", "priority_level"]
        
    def validate(self ,data):
        if not isinstance(data, dict):
            return False, "The data is not dict"

        missing = []
        for field in self.fields:
            if field not in data:
                missing.append(field)       
        if len(missing) > 0:
            return False, f"Missing fields: {missing}"

        return True, data
