Feature: Test Case 2 - Contact Successful Submission

  Scenario Outline: Submit contact form multiple times
    Given I open the home page
    When I navigate to contact page
    And I enter "<name>" "<email>" "<message>"
    And I click submit button
    Then I should see success message for "<name>"
    And I click back button


    Examples:
      | name   | email                  | message                     |
      | Samta  | samta1282006@gmail.com | Hello, this is test message 1 |
      | Samta1 | samta1282007@gmail.com | Hello, this is test message 2 |
      | Samta2 | samta1282008@gmail.com | Hello, this is test message 3 |
      | Samta3 | samta1282009@gmail.com | Hello, this is test message 4 |
      | Samta4 | samta1282010@gmail.com | Hello, this is test message 5 |