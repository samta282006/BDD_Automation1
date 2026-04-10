Feature: Test Case 3 - Shop Cart Validation

  Scenario: Verify subtotal, price and total
    Given I open the home page
    When I go to shop page
    And I buy products
    And I go to cart page
    Then I verify product subtotal
    And I verify total equals sum of subtotals