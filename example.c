#include <stdio.h>

// Simple math functions
int add(int a, int b) {
    return a + b;
}

int subtract(int a, int b) {
    return a - b;
}

int multiply(int a, int b) {
    return a * b;
}

int divide(int a, int b) {
    if (b == 0) return 0;
    return a / b;
}

// String functions
void print_hello() {
    printf("Hello from shared library!\n");
}

void print_message(const char* msg) {
    printf("Message: %s\n", msg);
}

// Helper function (static, won't be exported)
static int internal_helper() {
    return 42;
}

// Public function that uses the helper
int get_magic_number() {
    return internal_helper();
}

// More complex function
double calculate_average(int* numbers, int count) {
    if (count == 0) return 0.0;

    int sum = 0;
    for (int i = 0; i < count; i++) {
        sum += numbers[i];
    }

    return (double)sum / count;
}
