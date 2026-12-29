#include <stdio.h>

void print_numbers(void)
{
    int i;

    printf("Printing numbers from 1 to 5\n");

    for (i = 1; i <= 5; i++)
    {
        printf("Number: %d\n", i);
    }

    printf("Finished printing numbers\n");
}

int main(void)
{
    print_numbers();
    return 0;
}
