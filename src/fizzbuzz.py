def convert_fizzbuzz(number): 
   if not isinstance(number, int) or number < 1: 
       raise ValueError("Input must be a positive integer") 
 
   if number % 3 == 0 and number % 5 == 0: 
       return "FizzBuzz" 
 
   if number % 3 == 0: 
       return "Fizz" 
 
   if number % 5 == 0: 
       return "Buzz" 
 
   return str(number) 
