# Python Engineering Unit Converter

Convert common length, pressure, and temperature units using explicit conversion rules.

## Objective
Practice dimensional categories and tested unit conversions.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+; supported units are listed in `src/converter.py`.

## Working Principle
Length and pressure values convert through SI base units; temperature conversions use Celsius as the intermediate. Converting between unrelated dimensions is rejected.

## Implementation
The `convert(value, source, target)` function validates finite numbers and unit category; the CLI accepts a value and two unit names.

## Execution Instructions
`python src/converter.py 100 cm m`; run `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: utility software.

## Results and Output
`100 cm` converts to `1.0 m` under the implemented definitions.

## Applications
Engineering calculations and unit-conversion practice.

## Future Improvements
Add more SI and customary units with authoritative definitions and tests.
