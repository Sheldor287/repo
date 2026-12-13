# <Stdio.h>
`stdio.h` stands for Standard Input/Output header. It is a built-in library file in C that gives your program the tools it needs to communicate with the outside world—like reading input from a keyboard, printing text to the terminal, and reading or writing files.

## Why You Need It
On its own, the core C language doesn't actually know how to print text to your screen or read what you type. Those capabilities live in the C Standard Library. By putting `#include <stdio.h>` at the very top of your file, you are telling the C preprocessor to copy the declarations for those input/output functions into your program before it compiles.

## Common Tools Inside `<stdio.h>`
- printf(): Prints formatted text and variables to the console/terminal e.g., printf("Hello, world!\n");

- scanf(): Reads formatted input typed by the user into variables.

- fopen() / fclose(): Opens and closes files on your computer's hard drive.

- fgets() / fputs(): Reads and writes lines of text to and from files or standard streams.

## How the Syntax Breaks Down
`#include:` A preprocessor directive that pulls external code into your file before compilation begins.

`Angle brackets < >:` Tell the compiler to look for this file in the system's built-in standard library folders (as opposed to double quotes " ", which tell it to look in your own local project folder first).

`.h:` Stands for header file—a file that acts like a table of contents, listing what functions exist and what inputs/outputs they expect, while the actual compiled machine code for those functions gets linked in automatically when you build your .exe.