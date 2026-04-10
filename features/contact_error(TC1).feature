Feature: Test Case 1 - Contact Error Validation

  Scenario: Verify error messages and clearing after filling fields
    Given I open the home page
    When I navigate to contact page
    And I click submit button
    Then I should see error messages
    When I enter mandatory fields
    Then error messages should disappear