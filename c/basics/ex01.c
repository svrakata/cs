#include <stdio.h>

int main(void)
{
    int l = 120;
    printf("int is %zu bytes\n", sizeof(l));
    unsigned int u = 4;
    printf("unsigned int is %zu bytes\n", sizeof(u));
    char c = 'A';
    printf("char is %zu bytes\n", sizeof(c));
    short s = 2;
    printf("short is %zu bytes\n", sizeof(s));
    long ld = 5;
    printf("long is %zu bytes\n", sizeof(ld));
    long long ll = 6;
    printf("long long is %zu bytes\n", sizeof(ll));
    double d = 3.14;
    printf("double is %zu bytes\n", sizeof(d));
    float f = 3.14;
    printf("float is %zu bytes\n", sizeof(f));

    bool b = true;
    printf("bool is %zu bytes\n", sizeof(b));

    return 0;
}