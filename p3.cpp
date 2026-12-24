#include <iostream>
#include <string>

// Count the common prefix of a number and its reversal. For a palindrome
// every position matches, including the middle digit of odd-length numbers.
// O(n) time, O(1) extra space beyond the input.
std::size_t matchingPrefix(const std::string& digits)
{
    const auto first = digits.find_first_not_of('0');
    if (first == std::string::npos)
        return 1; // All representations of zero have one significant digit.

    const auto length = digits.size() - first;
    std::size_t matched = 0;
    while (matched < length &&
           digits[first + matched] == digits[digits.size() - 1 - matched])
        ++matched;
    return matched;
}

int main()
{
    std::string digits;
    if (!(std::cin >> digits) ||
        digits.find_first_not_of("0123456789") != std::string::npos) {
        std::cerr << "Enter a non-negative decimal integer.\n";
        return 1;
    }
    std::cout << "output : " << matchingPrefix(digits) << '\n';
}
