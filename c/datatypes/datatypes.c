# include <stdio.h>
#include <stdbool.h> // nicer boolean type


 // Standard int
int age = 25;
int temperature = 30;
int population = 10000;

// Int extensions
short int small_number = 10;
long int large_number = 1000000L;
long long int very_large_number = 10000000000LL;
unsigned int positive_number = 50;

// Floating point numbers
float pi = 3.14f;
double e = 2.718281828459045;
long double golden_ratio = 1.618033988749895L;
// float: 4 bytes, double: 8 bytes, long double: 16 bytes

// Characters
char initial = 'A';
char symbol = '#';
char digit = '5';

// Unlike Python, C gives you much more direct control and visibility into how variables occupy memory.
int main(void) {

    printf("Size of char: %zu bytes\n", sizeof(char));
    printf("Size of int: %zu bytes\n", sizeof(int));
    printf("Size of float: %zu bytes\n", sizeof(float));
    printf("Size of double: %zu bytes\n", sizeof(double));
    printf("Size of bool: %zu bytes\n", sizeof(bool));

    return 0;
}

// Expect an int: %d
// Expect a float: %f
// Expect a double: %lf
// Expect a char: %c
// Expect a string: %s
// Expect a pointer: %p
// Expect a size_t (unsigned int): %zu