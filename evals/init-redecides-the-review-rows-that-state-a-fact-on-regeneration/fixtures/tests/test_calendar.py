from room_booking.calendar import Booking, RoomCalendar


def test_accepts_a_first_booking():
    assert RoomCalendar().book(Booking("Alto", 9, 10)) is True


def test_refuses_an_overlapping_booking_of_the_same_room():
    calendar = RoomCalendar()
    calendar.book(Booking("Alto", 9, 11))
    assert calendar.book(Booking("Alto", 10, 12)) is False


def test_accepts_back_to_back_bookings():
    calendar = RoomCalendar()
    calendar.book(Booking("Alto", 9, 10))
    assert calendar.book(Booking("Alto", 10, 11)) is True


def test_accepts_the_same_slot_in_another_room():
    calendar = RoomCalendar()
    calendar.book(Booking("Alto", 9, 10))
    assert calendar.book(Booking("Tenor", 9, 10)) is True
