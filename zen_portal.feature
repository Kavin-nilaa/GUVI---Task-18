Feature: Zen Portal login and logout

  Background:
    Given the user is on the Zen Portal login page

  Scenario: Successful login
    When the user logs in with valid credentials
    Then the user should reach the dashboard

  Scenario: Unsuccessful login
    When the user logs in with invalid credentials
    Then the user should remain on the login page

  Scenario: Validate username and password input boxes
    Then the username input box should be displayed and enabled
    And the password input box should be displayed and enabled
    And the input boxes should accept text

  Scenario: Validate the submit button
    When the user enters valid credentials
    Then the submit button should be displayed and enabled
    When the user clicks the submit button
    Then the user should reach the dashboard

  Scenario: Validate the logout button
    When the user logs in with valid credentials
    Then the user should reach the dashboard
    When the user logs out
    Then the user should be back on the login page
