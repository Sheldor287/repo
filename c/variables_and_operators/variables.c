# include <stdio.h>

int main(void) {
    int a = 17;
    int b = 5;

    printf("\na: %d, b: %d\n", a, b);
    printf("Add: %d\n", a+b);
    printf("Subtract: %d\n", a-b);
    printf("Multiply: %d\n", a*b);
    printf("Divide: %f\n",(double)a/b);
    printf("Modulus: %d\n", a%b);
    return 0; 
}