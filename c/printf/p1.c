#include <stdio.h>

float line_total(int quantity, float price)
{
    return quantity * price;
}

void print_line(const char *labels[], size_t len)
{
    static const int widths[] = {10, 6, 6, 6};

    for (size_t i = 0; i < len; i++)
    {
        if (i == 0)
        {
            printf("|%-*s", widths[i], labels[i]);
        }
        else if (i == len - 1)
        {
            printf("|%*s|\n", widths[i], labels[i]);
        }
        else
        {
            printf("|%*s", widths[i], labels[i]);
        }
    }
}

int calculate_prod_total(int quantity, float price){
    return quantity * price;
}

int main(void)
{
    int coffee_quantity = 2;
    float coffee_price = 3.50;

    // int bread_quantity = 1;
    // float bread_price = 2.20;

    // int apples_quantity = 6;
    // float apples_price = 0.45;

    struct product
    {
        const char *name;
        int quantity;
        double price;
    };

    const struct product products[] = {
        {"Coffee", 2, 3.50},
        {"Bread", 1, 2.20},
        {"Apples", 6, 0.45}
    };

    const char *header[] = {"Item", "Qty", "Price", "Total"};
    print_line(header, 4);

    return 0;
}