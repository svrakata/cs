#include <stdio.h>

void boolean()
{
    int x = 1;
    if (x)
    {
        printf("x is true!\n");
    }
}

void basics()
{
    int i = 2;
    float f = 3.14;
    char *s = "Hellow world!";

    printf("%s i = %d and f = %f!\n", s, i, f);
}

int main(void)
{
    boolean();
    basics();

    return 0;
}