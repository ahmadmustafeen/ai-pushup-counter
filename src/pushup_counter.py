
class PushupCounter:
    def __init__(self, up_threshold=160, down_threshold=90):
        self.up_threshold = up_threshold
        self.down_threshold = down_threshold

        self.state = "unknown"
        self.reps = 0

    def update(self, angle):
        if angle is None:
            return self.reps

        # Detect the starting/up position
        if self.state == "unknown":
            if angle >= self.up_threshold:
                self.state = "up"

        # Detect movement down
        elif self.state == "up":
            if angle <= self.down_threshold:
                self.state = "down"

        # Detect return to up position and count one rep
        elif self.state == "down":
            if angle >= self.up_threshold:
                self.reps += 1
                self.state = "up"

        return self.reps
