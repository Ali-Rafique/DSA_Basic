#include <cctype>
#include <iostream>

int main()
{
    // Limit output to 199 rows for this console exercise.
    int k;
    if (!(std::cin >> k) || k < 1 || k > 100 ||
        (!std::cin.eof() && !std::isspace(std::cin.peek()))) {
        std::cerr << "Enter a height from 1 to 100 for the top half.\n";
        return 1;
    }

    // Mirror the upper half without repeating the widest row.
    for (int row = 1; row < 2 * k; ++row) {
        int width = row <= k ? row : 2 * k - row;
        for (int space = width; space < k; ++space)
            std::cout << ' ';
        for (int star = 0; star < width; ++star)
            std::cout << (star == 0 ? "*" : " *");
        std::cout << '\n';
    }
}
