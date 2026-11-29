from drivers.booking_driver import BookingDriver


def test_customer_books_two_tickets():
    # Given a movie has 20 available seats and the customer is 25
    driver = BookingDriver()
    driver.create_movie("Interstellar", 20)
    driver.create_customer("Alex", 25)

    # When the customer books 2 tickets
    driver.book_tickets(2)

    # Then the booking succeeds and 18 seats remain
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.seats_remaining() == 18

def test_customer_aged_thirteen_books_last_seat():
    # Given a movie has one seat left and the customer is 13
    driver = BookingDriver()
    driver.create_movie("Interstellar", 1)
    driver.create_customer("Sam", 13)

    # When the customer books one ticket
    driver.book_tickets(1)

    # Then the booking succeeds and no seats remain
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.seats_remaining() == 0


def test_underage_customer_is_rejected():
    # Given a movie has 20 seats and the customer is 12
    driver = BookingDriver()
    driver.create_movie("Interstellar", 20)
    driver.create_customer("Sam", 12)

    # When the customer requests one ticket
    driver.book_tickets(1)

    # Then the age requirement is reported and all 20 seats remain
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Customer does not meet age requirement"
    assert driver.seats_remaining() == 20


def test_zero_tickets_is_rejected():
    # Given a movie has 20 seats and the customer is 25
    driver = BookingDriver()
    driver.create_movie("Interstellar", 20)
    driver.create_customer("Alex", 25)

    # When the customer requests zero tickets
    driver.book_tickets(0)

    # Then the quantity is rejected and all 20 seats remain
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.seats_remaining() == 20


def test_request_exceeding_available_seats_is_rejected():
    # Given a movie has two seats left and the customer is 25
    driver = BookingDriver()
    driver.create_movie("Interstellar", 2)
    driver.create_customer("Alex", 25)

    # When the customer requests three tickets
    driver.book_tickets(3)

    # Then the request is rejected and both seats remain
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.seats_remaining() == 2


def test_sold_out_movie_booking_is_rejected():
    # Given a movie has no seats left and the customer is 25
    driver = BookingDriver()
    driver.create_movie("Interstellar", 0)
    driver.create_customer("Alex", 25)

    # When the customer requests one ticket
    driver.book_tickets(1)

    # Then the movie is reported as sold out and zero seats remain
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.seats_remaining() == 0