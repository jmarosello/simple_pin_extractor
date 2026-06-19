# 🔢 Pin Extractor

A simple Python project that extracts a numeric "PIN" from poems using a positional rule.

## What does it do?

The `pin_extractor` function takes a list of poems and returns a list of numeric strings. It works by counting the length of specific words in each line based on their position.

## Example

```python
poem1 = """Lorem ipsum dolor sit amet
 consectetur adipiscing elit
 Nulla eget nulla ut est
 facilisis sodales a eget
 augue."""

poem2 = """Ut pharetra est id lacus euismod
 eu gravida lectus rutrum
 Donec sollicitudin diam a risus ultrices
 sit amet mattis purus ultricies."""

poem3 = """Proin sed faucibus magna
 vel hendrerit justo
 Morbi sit amet blandit dolor"""

print(pin_extractor([poem1, poem2, poem3]))

Result: ['510540', '2745', '594']

What I Learned

How to work with multi-line strings and the split() method
Using enumerate() to get both the index and value at the same time
Building strings by concatenation inside loops
Appending the result of the loop to a list
Passing multiple arguments to a function with only one parameter
Converting a number to a string using str() so it will be accepted by a variable that expects a string

Future Improvements

Add more poems as test cases
Create a version that works with any text file
Add input validation
Make a version that explains why each number was chosen
Add comments on how it works
