Feature: Books API validation
  As a QA engineer
  I want to validate the Books API
  So that I can ensure backend functionality works correctly

  Scenario: Fetch all books successfully
    Given the Books API endpoint is available
    When I send a GET request to fetch all books
    Then the response status code should be 200
    And the response should contain a non-empty list of books

  Scenario: Fetch a single book successfully
    Given the Books API endpoint is available
    When I send a GET request to fetch book with id 1
    Then the response status code should be 200
    And the response should contain valid book details

  Scenario: Create a new book successfully
    Given the Books API endpoint is available
    When I send a POST request to create a new book
    Then the response status code should be 200
    And the created book response should match the request payload
