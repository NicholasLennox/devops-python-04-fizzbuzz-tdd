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

def test_invalid_inputs_raise_error():
    # Arrange
    number = -1

    # Act + Assert (exception should be raised)
    with pytest.raises(ValueError) as error:
        convert_fizzbuzz(number)

    # Assert (check message)
    assert str(error.value) == "Input must be a positive integer"
