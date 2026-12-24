/*
 * Temperature Converter (Celsius <-> Fahrenheit) using Conditional Statements
 * 26GE005 Problem Solving Using C - Mini Project
 *
 * Concepts used: if-else, switch, loops, functions, type conversion.
 */

#include <stdio.h>

/* Celsius to Fahrenheit: F = C * 9/5 + 32 */
float celsius_to_fahrenheit(float c)
{
    float f;

    /* 9.0 / 5.0 and not 9 / 5, because 9 / 5 is 1 in integer division */
    f = c * 9.0 / 5.0 + 32;
    return f;
}

/* Fahrenheit to Celsius: C = (F - 32) * 5/9 */
float fahrenheit_to_celsius(float f)
{
    float c;

    c = (f - 32) * 5.0 / 9.0;
    return c;
}

/* prints what the weather is like for a temperature in Celsius */
void weather(float c)
{
    if (c <= 0)
        printf("Weather: Freezing\n");
    else if (c < 15)
        printf("Weather: Cold\n");
    else if (c < 25)
        printf("Weather: Pleasant\n");
    else if (c < 35)
        printf("Weather: Warm\n");
    else if (c < 100)
        printf("Weather: Hot\n");
    else
        printf("Weather: Boiling or above\n");
}

int main()
{
    int choice, start = 0, end = 0, step = 0, i, rounded;
    float c, f;

    do {
        printf("\n=========== TEMPERATURE CONVERTER ===========\n");
        printf(" 1. Celsius to Fahrenheit\n");
        printf(" 2. Fahrenheit to Celsius\n");
        printf(" 3. Conversion table (Celsius to Fahrenheit)\n");
        printf(" 4. Celsius to Fahrenheit, rounded to whole number\n");
        printf(" 5. Exit\n");
        printf("=============================================\n");
        printf("Enter your choice: ");
        if (scanf("%d", &choice) != 1) {
            printf("Invalid input. Please enter a number.\n");
            return 0;
        }

        switch (choice) {
        case 1:
            printf("Enter temperature in Celsius: ");
            if (scanf("%f", &c) != 1) {
                printf("Invalid input. Please enter a number.\n");
                return 0;
            }
            if (c < -273.15)
                printf("Error: %.2f C is below absolute zero (-273.15 C).\n", c);
            else {
                f = celsius_to_fahrenheit(c);
                printf("%.2f C = %.2f F\n", c, f);
                weather(c);
            }
            break;

        case 2:
            printf("Enter temperature in Fahrenheit: ");
            if (scanf("%f", &f) != 1) {
                printf("Invalid input. Please enter a number.\n");
                return 0;
            }
            if (f < -459.67)
                printf("Error: %.2f F is below absolute zero (-459.67 F).\n", f);
            else {
                c = fahrenheit_to_celsius(f);
                printf("%.2f F = %.2f C\n", f, c);
                weather(c);
            }
            break;

        case 3:
            printf("Start (C): ");
            scanf("%d", &start);
            printf("End (C):   ");
            scanf("%d", &end);
            printf("Step (C):  ");
            scanf("%d", &step);
            if (step <= 0 || start > end)
                printf("Need step > 0 and start <= end.\n");
            else if (start < -273)
                printf("Error: start is below absolute zero.\n");
            else {
                printf("\n  Celsius | Fahrenheit\n");
                printf(" ---------+-----------\n");
                for (i = start; i <= end; i = i + step) {
                    f = celsius_to_fahrenheit(i);   /* int is converted to float */
                    printf(" %8d | %9.2f\n", i, f);
                }
            }
            break;

        case 4:
            printf("Enter temperature in Celsius: ");
            if (scanf("%f", &c) != 1) {
                printf("Invalid input. Please enter a number.\n");
                return 0;
            }
            if (c < -273.15)
                printf("Error: %.2f C is below absolute zero (-273.15 C).\n", c);
            else {
                f = celsius_to_fahrenheit(c);
                /* (int) cast drops the decimal part, so add 0.5 first to round */
                if (f >= 0)
                    rounded = (int)(f + 0.5);
                else
                    rounded = (int)(f - 0.5);
                printf("%.2f C = %.2f F, about %d F when rounded\n", c, f, rounded);
            }
            break;

        case 5:
            printf("Goodbye!\n");
            break;

        default:
            printf("Invalid choice. Please enter 1-5.\n");
        }
    } while (choice != 5);

    return 0;
}
