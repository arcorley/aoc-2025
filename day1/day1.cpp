#include <fstream>
#include <iostream>
#include <string>


int main()
{
    std::ifstream inputFile("input.txt");

    if (!inputFile.is_open())
    {
        std::cerr << "Error: could not open the file" << std::endl;
        return 1;
    }

    std::string line;
    int crossedZeroCnt = 0;
    int currentValue = 50;
    const int maxValue = 99;
    const int minValue = 0;

    while (std::getline(inputFile, line))
    {
        std::cout << line << std::endl;
        const char first = line.at(0);
        const std::string amountStr = line.substr(1);
        int amount = std::stoi(amountStr);

        std::cout << "Current position: " << currentValue << std::endl;

        if (first == 'R')
        {
            crossedZeroCnt += ((currentValue + amount) / 100);
            const int remaining = maxValue - currentValue;
            std::cout << "Remaining: " << remaining << std::endl;
            amount = amount % 100;
            if (remaining >= amount)
            {
                currentValue += amount;
            }
            else
            {
                currentValue = (amount + currentValue) - maxValue - 1;
            }
        }
        else
        {
            if (currentValue == 0)
            {
                crossedZeroCnt += amount / 100;
            }
            else if (amount >= currentValue)
            {
                crossedZeroCnt += 1 + (amount - currentValue) / 100;
            }
            amount = amount % 100;
            if (currentValue - amount < minValue)
            {
                const int offset = amount - currentValue;
                currentValue = maxValue - offset + 1;
            }
            else
            {
                currentValue -= amount;
            }
        }

        if (currentValue < minValue || currentValue > maxValue)
        {
            std::cout << "Something's fucked up" << std::endl;
            return 1;
        }

        std::cout << "Calculated new current value: " << currentValue << std::endl;
    }

    std::cout << "Crossed zero count: " << crossedZeroCnt << std::endl;

    inputFile.close();
}