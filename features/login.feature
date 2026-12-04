Feature: Swag Labs authentication
  Scenario: Successful login
    Given the login page is open
    When I log in as "standard_user" with password "secret_sauce"
    Then the products page is displayed

  Scenario: Locked user
    Given the login page is open
    When I log in as "locked_out_user" with password "secret_sauce"
    Then the error contains "locked out"

  Scenario: Invalid password
    Given the login page is open
    When I log in as "standard_user" with password "wrong_password"
    Then the error contains "Username and password do not match"
