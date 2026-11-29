# Feature: Movie Ticket Booking



## Scenario: Successful two-ticket booking



- **Given** a movie has 20 available seats and the customer is 25 years old

- **When** the customer requests 2 tickets

- **Then** the booking succeeds with the message `Booking successful`

- **And** 18 seats remain



## Scenario: A 13-year-old books the last seat



- **Given** a movie has 1 available seat and the customer is 13 years old

- **When** the customer requests 1 ticket

- **Then** the booking succeeds with the message `Booking successful`

- **And** 0 seats remain



## Scenario: Underage customer



- **Given** a movie has 20 available seats and the customer is 12 years old

- **When** the customer requests 1 ticket

- **Then** the booking is rejected with the message `Customer does not meet age requirement`

- **And** 20 seats remain



## Scenario: Invalid ticket quantity



- **Given** a movie has 20 available seats and the customer is 25 years old

- **When** the customer requests 0 tickets

- **Then** the booking is rejected with the message `Invalid ticket quantity`

- **And** 20 seats remain



## Scenario: Insufficient seats



- **Given** a movie has 2 available seats and the customer is 25 years old

- **When** the customer requests 3 tickets

- **Then** the booking is rejected with the message `Not enough seats available`

- **And** 2 seats remain



## Scenario: Sold-out movie



- **Given** a movie has 0 available seats and the customer is 25 years old

- **When** the customer requests 1 ticket

- **Then** the booking is rejected with the message `Movie sold out`

- **And** 0 seats remain
