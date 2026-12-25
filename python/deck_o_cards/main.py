from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int
    z: int

    def __add__(self, other: "Point") -> "Point":
        if not isinstance(other, Point):
            return NotImplemented

        return Point(
            self.x + other.x,
            self.y + other.y,
            self.z + other.z,
        )


point = Point(1,2,3)
