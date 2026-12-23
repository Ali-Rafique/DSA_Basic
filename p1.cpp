#include <iostream>
#include <sstream>
#include <string>

// Compare decimal digits without converting the number to a fixed-width type.
// O(n) time and O(1) extra space beyond the input string.
bool strictlyIncreasing(const std::string& digits)
{
    // Leading zeros do not change the value of a number.
    auto first = digits.find_first_not_of('0');
    if (first == std::string::npos)
        return true; // Zero is a single digit.

    for (auto i = first + 1; i < digits.size(); ++i) {
        if (digits[i] <= digits[i - 1])
            return false;
    }
    return true;
}

int main()
{
    std::string line, digits, extra;
    std::getline(std::cin, line);
    std::istringstream input(line);
    if (!(input >> digits) || input >> extra ||
        digits.find_first_not_of("0123456789") != std::string::npos) {
        std::cerr << "Enter one non-negative decimal integer.\n";
        return 1;
    }

    std::cout << (strictlyIncreasing(digits) ? "Strictly Increasing Number"
                                            : "Not a Strictly Increasing Number")
              << '\n';
}
