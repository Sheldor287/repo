#include <stdio.h>

// C includes assignment operations like in python:

int main(void) {
    int x = 10;
    printf("\nx: %d\n", x);
    x += 5;
    printf("x after +=5: %d\n", x);
    x *= 2;
    printf("x after *=2: %d\n\n", x);
    

    // It also includes incremental operators:
    int y = 5;
    printf("y: %d\n", y);
    y++;
    printf("y after y++: %d\n", y);
    return 0;
}