# questions.py

questions_db = {
    "python": [
        ("Which keyword creates a function?",
         ["func", "def", "function"], "def",
         "Functions in Python are defined using the `def` keyword."),

        ("Which operator is exponentiation?",
         ["^", "**", "%"], "**",
         "`**` is the power operator in Python (e.g., 2**3 = 8)."),

        ("What does input() return?",
         ["int", "string", "float"], "string",
         "`input()` always returns a string unless type-casted."),

        ("Which module handles regex?",
         ["regex", "pyregex", "re"], "re",
         "`re` is the official regex module in Python."),

        ("Which keyword is used to handle exceptions?",
         ["try", "catch", "except"], "try",
         "Exception handling starts with the `try` block."),

        ("Which collection type is immutable?",
         ["list", "set", "tuple"], "tuple",
         "Tuples are immutable sequences in Python."),

        ("What is PEP 8?",
         ["Style guide", "Package manager", "Debugger"], "Style guide",
         "PEP 8 is the official Python style guide."),

        ("What is the output type of range() in Python 3?",
         ["list", "range object", "tuple"], "range object",
         "`range()` returns a range object, not a list."),

        ("Which keyword defines a class?",
         ["object", "class", "struct"], "class",
         "Classes are created using the `class` keyword."),

        ("What does len() do?",
         ["Returns size", "Returns type", "Returns id"], "Returns size",
         "`len()` returns the number of items in an object."),
    ],

    "java": [
        ("Java is ___ language.",
         ["Compiled", "Interpreted", "Both"], "Both",
         "Java is compiled to bytecode and interpreted by the JVM."),

        ("Which keyword defines a class?",
         ["object", "struct", "class"], "class",
         "Classes in Java are defined using `class`."),

        ("Which method is the entry point of a Java program?",
         ["start()", "main()", "run()"], "main()",
         "Execution begins from `public static void main(String[] args)`."),

        ("What does JVM stand for?",
         ["Java Virtual Machine", "Java Version Manager", "Java Variable Machine"], "Java Virtual Machine",
         "JVM runs Java bytecode."),

        ("Which keyword is used for inheritance?",
         ["extends", "implements", "inherits"], "extends",
         "`extends` is used when one class inherits another."),

        ("Which keyword is used to create an object?",
         ["this", "new", "create"], "new",
         "`new` allocates memory for objects."),

        ("Which type is used to store true/false?",
         ["bool", "boolean", "truth"], "boolean",
         "`boolean` is the Java type for true/false values."),

        ("Arrays in Java are:",
         ["Objects", "Primitives", "Keywords"], "Objects",
         "Arrays are objects in Java."),

        ("Which keyword is used to handle exceptions?",
         ["catch", "try", "throw"], "try",
         "`try` starts the exception handling block."),

        ("Which keyword is used to prevent inheritance?",
         ["static", "final", "const"], "final",
         "`final` prevents further inheritance or modification."),
    ],

    "c": [
        ("Which symbol ends a C statement?",
         [".", ";", ":"], ";",
         "Every statement in C ends with a semicolon."),

        ("Which function prints output to the screen?",
         ["display()", "printf()", "print()"], "printf()",
         "`printf()` is used to print formatted output."),

        ("Which header file is needed for printf()?",
         ["stdio.h", "stdlib.h", "string.h"], "stdio.h",
         "`stdio.h` contains declarations for input/output functions."),

        ("Which data type stores integers?",
         ["char", "int", "float"], "int",
         "`int` is used for integer values."),

        ("What does '==' do?",
         ["Assignment", "Equality check", "Reference"], "Equality check",
         "`==` compares two values."),

        ("What is an array?",
         ["Single variable", "Collection of same type", "Function"], "Collection of same type",
         "An array is a collection of elements of the same type."),

        ("Which operator gets the address of a variable?",
         ["&", "*", "->"], "&",
         "`&` is the address-of operator."),

        ("Which keyword is used to define a constant?",
         ["final", "const", "#define"], "#define",
         "`#define` defines symbolic constants at preprocessor level."),

        ("What is the index of the first element in an array?",
         ["0", "1", "-1"], "0",
         "C arrays are 0-indexed."),

        ("Which loop is guaranteed to run at least once?",
         ["for", "while", "do-while"], "do-while",
         "`do-while` executes the body before checking the condition."),
    ],

    "cpp": [
        ("C++ is:",
         ["Procedural only", "Object-oriented only", "Multi-paradigm"], "Multi-paradigm",
         "C++ supports procedural, OOP, and generic programming."),

        ("Which operator is used for scope resolution?",
         [".", "::", "->"], "::",
         "`::` is the scope resolution operator."),

        ("Which keyword is used to create a class?",
         ["class", "struct", "object"], "class",
         "`class` defines a class in C++."),

        ("Which feature allows function name reuse with different parameters?",
         ["Overriding", "Overloading", "Templating"], "Overloading",
         "Function overloading allows same name with different parameters."),

        ("Which keyword is used for inheritance?",
         [":", "extends", "implements"], ":",
         "Inheritance in C++ is specified with `:` followed by access specifier."),

        ("Which library is needed for cout?",
         ["<stdio.h>", "<iostream>", "<string>"], "<iostream>",
         "`<iostream>` defines `cout`, `cin`, etc."),

        ("Which operator allocates memory dynamically?",
         ["malloc", "new", "alloc"], "new",
         "`new` dynamically allocates memory in C++."),

        ("Which keyword is used to free memory allocated with new?",
         ["delete", "free", "remove"], "delete",
         "`delete` frees memory allocated by `new`."),

        ("What is a constructor?",
         ["Normal function", "Special function", "Macro"], "Special function",
         "Constructor initializes an object when it is created."),

        ("Which keyword prevents modifying a variable?",
         ["static", "const", "final"], "const",
         "`const` makes a variable read-only after initialization."),
    ],

    "javascript": [
        ("Which keyword declares a variable?",
         ["var", "int", "define"], "var",
         "`var`, `let`, and `const` are used; `var` is classic."),

        ("Which function logs output to console?",
         ["log()", "console.log()", "print()"], "console.log()",
         "`console.log()` prints to the browser console."),

        ("What is NaN?",
         ["Not a number", "Null", "Undefined"], "Not a number",
         "NaN stands for 'Not a Number'."),

        ("Which operator checks value and type?",
         ["==", "===", "="], "===",
         "`===` checks both value and type."),

        ("Which type is used for lists?",
         ["Object", "Array", "List"], "Array",
         "Arrays hold ordered collections in JS."),

        ("Which keyword declares a block-scoped variable?",
         ["var", "let", "scope"], "let",
         "`let` and `const` are block-scoped."),

        ("What is JSON?",
         ["Markup", "Database", "Data format"], "Data format",
         "JSON is a lightweight data-interchange format."),

        ("Which method adds element to array end?",
         ["push()", "append()", "add()"], "push()",
         "`push()` appends an item to the end of an array."),

        ("What is 'undefined'?",
         ["No value assigned", "Null", "Error"], "No value assigned",
         "`undefined` means a variable exists but has no value yet."),

        ("Which object represents the HTML page?",
         ["window", "document", "page"], "document",
         "`document` represents the DOM."),
    ],

    "r": [
        ("Which symbol assigns a value in R?",
         ["=", "<-", "=="], "<-",
         "`<-` is the traditional assignment operator in R."),

        ("What is the basic data structure in R?",
         ["Vector", "Matrix", "Data frame"], "Vector",
         "Vectors are the most basic data structure in R."),

        ("Which function shows the first rows of a data frame?",
         ["head()", "top()", "start()"], "head()",
         "`head()` shows the first few rows."),

        ("Which function reads a CSV file?",
         ["readfile()", "read.csv()", "csv()"], "read.csv()",
         "`read.csv()` imports CSV files."),

        ("Which operator tests equality?",
         ["=", "==", "<-"], "==",
         "`==` compares two values in R."),

        ("Which function shows structure of an object?",
         ["str()", "show()", "summary()"], "str()",
         "`str()` displays the internal structure of an object."),

        ("What class is a table of rows and columns?",
         ["matrix", "data.frame", "list"], "data.frame",
         "`data.frame` is used for tabular data."),

        ("Which function combines vectors by row?",
         ["cbind()", "rbind()", "bind()"], "rbind()",
         "`rbind()` binds by rows."),

        ("Which symbol is used for comments?",
         ["//", "#", "--"], "#",
         "Comments in R start with `#`."),

        ("Which function plots a simple graph?",
         ["graph()", "plot()", "draw()"], "plot()",
         "`plot()` creates basic plots in R."),
    ],
}

yt_links = {
    "python": {
        "beginner": "https://www.youtube.com/watch?v=rfscVS0vtbw",
        "intermediate": "https://www.youtube.com/watch?v=HGOBQPFzWKo",
        "advanced": "https://www.youtube.com/watch?v=HGOBQPFzWKo"
    },
    "java": {
        "beginner": "https://www.youtube.com/watch?v=eIrMbAQSU34",
        "intermediate": "https://www.youtube.com/watch?v=grEKMHGYyns",
        "advanced": "https://www.youtube.com/watch?v=5WJgeVqH6VU"
    },
    "c": {
        "beginner": "https://www.youtube.com/watch?v=KJgsSFOSQv0",
        "intermediate": "https://www.youtube.com/watch?v=87SH2Cn0s9A",
        "advanced": "https://www.youtube.com/watch?v=8Ib3eQJYvWo"
    },
    "cpp": {
        "beginner": "https://www.youtube.com/watch?v=vLnPwxZdW4Y",
        "intermediate": "https://www.youtube.com/watch?v=1v_4dL8l8pQ",
        "advanced": "https://www.youtube.com/watch?v=Rub-JsjMhWY"
    },
    "javascript": {
        "beginner": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
        "intermediate": "https://www.youtube.com/watch?v=8dWL3wF_OMw",
        "advanced": "https://www.youtube.com/watch?v=PoRJizFvM7s"
    },
    "r": {
        "beginner": "https://www.youtube.com/watch?v=_V8eKsto3Ug",
        "intermediate": "https://www.youtube.com/watch?v=32o0DnuRjfg",
        "advanced": "https://www.youtube.com/watch?v=5ZADYThdXbI"
    }
}
