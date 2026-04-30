class SignalController:
    def get_signal_time(self, count):
        if count > 20:
            return 60, "HIGH TRAFFIC"
        elif count > 10:
            return 40, "MEDIUM TRAFFIC"
        else:
            return 20, "LOW TRAFFIC"