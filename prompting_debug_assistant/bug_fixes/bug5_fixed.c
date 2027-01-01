#include <stdio.h>

/* Return the largest value in a non-empty array. */
int find_max(const int *values, int size)
{
    int max = values[0];

    for (int i = 0; i < size; i++) {
        if (values[i] > max) {
            max = values[i];
        }
    }
    return max;
}

int main(void)
{
    int temperatures[] = {-12, -5, -30, -8};
    int size = sizeof(temperatures) / sizeof(temperatures[0]);

    printf("Warmest: %d\n", find_max(temperatures, size));
    return 0;
}
