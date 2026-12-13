import math
import time

import pendulum

class Controller:
    def __init__(self, pendulum: pendulum.Pendulum):
        self.pendulum = pendulum
        self.lastUpdate = time.time()
        self.wasDown: bool = False
        self.uprightBoost: bool = False
        self.uprightBoostForce: float = 1000

    def update(self) -> float:
        now = time.time()
        dt = now - self.lastUpdate

        # skip calculation if dt is 0
        if dt == 0:
            self.lastUpdate = now
            return 0

        angle = self.pendulum.getAngle()
        velocity = self.pendulum.getVelocity()
        cartPos = self.pendulum.getCartPos()
        cartVelocity = self.pendulum.getCartVelocity()
        pAngle = (angle + math.pi) % (2 * math.pi)
        angleSetpoint = math.pi
        #print(abs(cartPos) < 0.2 and abs(cartVelocity) < 0.1, cartVelocity)    condition for flip up maneuver

        correctiveCommand: float = 0

        if self.uprightBoost:
            if angle < math.pi / 2 or angle > math.pi * 2 - (math.pi / 2):
                self.wasDown = False
                self.uprightBoost = False
            return self.uprightBoostForce

        if self.wasDown:
            if abs(cartPos) < 0.2 and abs(cartVelocity) < 0.2:
                self.uprightBoost = True
            pAngle = (pAngle - math.pi) % (2 * math.pi)
            angleSetpoint = math.pi

            angleSetpoint += cartPos * 0.1
            angleSetpoint += (cartVelocity * 0.6) * (min(abs(cartPos * 0.1), 0.9) + 0.2)  # D and D relax
            angleSetpoint += cartPos * 0.02

            angleSetpoint = min(max(angleSetpoint, math.pi - math.pi / 8), math.pi + math.pi / 8)

            correctiveCommand += (pAngle - angleSetpoint) * 100
            correctiveCommand += velocity * 100
            if angle < math.pi / 2 or angle > math.pi * 2 - (math.pi / 2):
                return -correctiveCommand
            return correctiveCommand

        # cart PID

        angleSetpoint += cartPos * 0.1
        angleSetpoint += (cartVelocity * 0.3) * (min(abs(cartPos * 0.1), 0.9) + 0.2)  # D and D relax
        angleSetpoint += cartPos * 0.02

        angleSetpoint = min(max(angleSetpoint, math.pi - math.pi / 8), math.pi + math.pi / 8)

        if self.wasDown:
            return 0

        # pendulum PID
        if angle < math.pi / 2 or angle > math.pi * 2 - (math.pi / 2):
            # upright
            # negative = right
            correctiveCommand += -(pAngle - angleSetpoint) * 1000     # P
            correctiveCommand += -velocity * 100                # D
        else:
            # downright
            # negative = left
            # correctiveCommand += (pAngle - angleSetpoint) * 100
            # correctiveCommand += velocity * 100
            self.wasDown = True

        self.lastUpdate = now

        return correctiveCommand

    def unpause(self):
        self.lastUpdate = time.time()