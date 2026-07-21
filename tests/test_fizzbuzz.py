from fizzbuzz import convert_fizzbuzz 
import pytest
 
def test_returns_number_as_string_for_non_fizzbuzz_numbers(): 
   # Arrange 
   number = 1 
 
   # Act 
   result = convert_fizzbuzz(number) 
 
   # Assert 
   assert result == "1" 

def test_returns_fizz_for_multiples_of_three(): 
   # Arrange 
   number = 3 
 
   # Act 
   result = convert_fizzbuzz(number) 
 
   # Assert 
   assert result == "Fizz"
   
def test_returns_buzz_for_multiples_of_five(): 
   # Arrange 
   number = 5 
 
   # Act 
   result = convert_fizzbuzz(number) 
 
   # Assert 
   assert result == "Buzz" 

def test_returns_fizzbuzz_for_multiples_of_three_and_five(): 
   # Arrange 
   number = 15 
 
   # Act 
   result = convert_fizzbuzz(number) 
 
   # Assert 
   assert result == "FizzBuzz" 

def test_negative_number_raises_error():
    # Arrange
    number = -1

    # Act (+Assert)
    with pytest.raises(ValueError) as error:
        convert_fizzbuzz(number)

    # Assert
    assert str(error.value) == "Value must be a positive integer"

def test_non_integer_number_raises_error():
    # Arrange
    number = "-1"

    # Act (+Assert)
    with pytest.raises(ValueError) as error:
        convert_fizzbuzz(number)

    # Assert
    assert str(error.value) == "Value must be a positive integer"
