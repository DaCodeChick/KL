---
source_file: R2-kre-philos-and-adv-20080907191720.html
original_url: http://www.haxial.com/products/kre/docs/philos-and-adv.html
wayback_capture_url: https://web.archive.org/web/20080907191720/http://www.haxial.com/products/kre/docs/philos-and-adv.html
wayback_capture_timestamp: 20080907191720
note: Mechanically converted mirror. Authoritative source is the original HTML in docs/recovery/R2/raw/html/ (R2 candidate; not the KL-old corpus).
---

*The Haxial Programming Language*

# Design Philosophy and Advantages

## Target Audience

The intended target audience/userbase of Haxial Compiler includes:

- Software Engineers.
 Software Developers.
 Programmers.
 Businesses needing software developed.
 People wanting something more powerful than a scripting language.
 People interested in learning how to make their own software.
 People needing practical/pragmatic software solutions.

The following types of people are welcome to use Haxial Compiler, however note that they are not the intended/main target audience of this software.

- Computer Scientists.
 Mathematicians.
 Physicists.
 Academics.
 Doctorate/PhD holders.

Here are 2 definitions of Software Engineering:

> "the application of a systematic, disciplined, quantifiable approach to the development, operation, and maintenance of software"
> ("IEEE Standard Glossary of Software Engineering Terminology", IEEE std 610.12-1990.)

> "the establishment and use of sound engineering principles in order to economically obtain software that is reliable and works efficiently on real machines"
> (F.L. Bauer.  "Software Engineering: Report of a conference sponsored by the NATO Science Committee, Garmisch, Germany, 7-11 Oct. 1968", published Jan 1969.)

## Ease of Use

The Haxial programming language ("KL") is designed to be simple and easy to use and understand, however there is a limit to how simple it can be made because it must also be suitable for real-world applications.  It is intended to be suitable, practical, and effective for real-world software as opposed to toy, academic, experimental, or prototype software.

Therefore some things in Haxial Compiler are less simple than they could be in theory (because of real-world considerations), and there are still some learning challenges for people new to software engineering.  Overall the Haxial language is far easier to learn and use than the C and C++ programming languages.

The Haxial language is meant to be simple but that is not intended to mean minimalist in the facilities it provides.  It is intended to be comprehensive, providing many useful facilities (building blocks) in a simple manner without complication and obscurity, and without requiring arcane syntax.

## Memory Allocation

Memory allocation and deallocation is managed automatically.  There are commands to create objects, but there is NO command to delete an object.  The object will be automatically destroyed (and its memory deallocated and made available for reuse) when there are no more references to it.  If you wish to cause the destruction of an object, you can cause this by removing all references to the object.

A reference to an object can be removed by setting the reference variable to the null reference, or by setting the variable to refer to a different object, or indirectly by causing the destruction of a "parent" object that contained the reference.

Usually you can create objects and forget about the issue of their eventual destruction.  When the last reference to an object is removed or set to null, the memory is deallocated and made available for reuse immediately or promptly.  There is no significant delay.

Compare this behavior with the C++ language, where memory is normally managed explicitly and manually by the programmer, creating a considerable burden for the programmer.  In C++, it is easy to make the mistake of using an object after deleting it, causing the program to crash.  Whereas in the Haxial language, it is impossible to make this mistake because there is no command for deleting objects, and the object will remain valid until all references to it are removed.  In C++, it is easy to refer to a deleted object.  In the Haxial language, it is impossible to refer to a deleted object.

## Crashes

A program crash is a sudden severe failure, causing immediate forced termination of the program (and thus possible loss of data).  In the C++ language, it is easy to accidentally or deliberately write a program that crashes.  There are multiple different ways of causing a crash in a C++ program.  Whereas it is by definition impossible for a KL program to crash (unless safety checks are disabled).

However it is conceivable that the runtime environment or system managing the KL program might crash, if it contains a bug.  If a crash occurs when running a KL program, it is by definition always the fault of the runtime environment or system or compiler, not the KL program.   There should be nothing a KL program can do to cause a crash (when safety checks are enabled).

If a KL program attempts to do something impossible or incorrect, then an error message is displayed to the user (and the program is NOT terminated).  So it IS possible to write a KL program that causes an error message, but it is NOT possible to write a KL program that crashes (if a crash does occur, then it is the runtime environment or system crashing, not the program itself crashing).

In C++, it is easy to accidentally or deliberately write beyond the end of a buffer.  This is known as a "buffer overflow".  It causes the program to crash or malfunction, and can also create a security hole that can be exploited by attackers.  Whereas with Haxial Compiler, programs are prevented from writing beyond the end of buffers (if they attempt it, an error message is simply displayed).

Consequently, KL programs are usually more reliable and secure than programs written in C++.

Even if you do succeed in writing a reliable and secure program in C++, how much time and effort was wasted being extra careful to avoid the easily made mistakes?  How much quicker and easier would it have been to write the program if there was no need to be constantly vigilant regarding the easily made disasterous mistakes?  How much time could have been saved if there was no need to double and triple check the program code looking for potential crashes or security holes?  And when you have eventually written the program and satisfied yourself that it free of crashes and security holes, what if you need to make some changes to it or add some new features?  That will immediately re-introduce the possibility of crashes and security holes.

## Cross-Platform Portability

The Haxial language is designed from the very beginning to be cross-platform / portable, meaning able to run on different operating systems and in different environments.

A KL program is written the same way regardless of which operating system it will be run in.  There is no need to write a different version of your program for each operating system.  The same source code works for all.

In some situations, you might make your program detect the current operating system and behave differently, but usually (in nearly all cases) a KL program is written without regard for which operating system it will run in.

Compare this to the C++ language.  The C++ language itself is mostly the same across different operating systems, however the functions that interface with the operating system are very different.  C/C++ has a small library of standardized functions that operate much the same on different operating systems, but these are woefully insufficient for most real-world applications, necessitating the use of non-standardized OS-specific functions in most cases, ending or eroding cross-platform portability.

## Portable Verifiable Executable Format

When KL source code is compiled, it is compiled to a portable and verifiable executable format.  Programs are deployed/distributed to end-users in this portable verifiable format (compiling to a standalone native code program file is also supported).  When the user installs the portable program on their computer, it can then be converted to native machine code format for best performance.

The native machine code generated on the user's computer can be optimized for the particular type and model of CPU in the user's computer, and the Operating System they are running.  Note that it can be optimized for the particular MODEL of the CPU in the computer, not only the general architecture of the CPU.  This method can achieve the best possible performance because the native machine code is made specifically for the particular CPU in the user's computer, rather than being made in a slower general manner for all CPU's conforming to a general architecture.

Furthermore, the portable executable format is verifiable, whereas native machine code is difficult or impossible to properly verify.  Before converting the program to native machine code and running it, the portable executable format can be verified to ensure that it does not perform various malicious or unsafe actions.  Thus security and reliability is increased.

A program written in the C/C++ language is usually compiled to non-portable unverifiable native machine code, and also distributed in that format.  It is impractical to distribute a different version of the program for every single model of CPU that the users might be using, so typically the C/C++ program is compiled for the lowest common denominator of CPU, or is compiled in a generic manner avoiding CPU-specific features, potentially sabotaging performance.

When a user receives a C/C++ program in native machine code format, they are being forced to trust the program to an unreasonably high extent because the native machine code is mostly unverifiable.  The advantages of distributing programs in a portable verifiable format are very substantial.

## Speed

Haxial Compiler can produce fully native machine code programs, running at the full speed of the CPU.  The Haxial programming language (KL) is capable of making programs that run at the maximum possible speed or close to it (same as the C programming language).

Speed, reliability, and security are all important, however reliability and security are more important.  When there is a conflict between speed and reliability or security, reliability and security are favored.

People do not notice if a program runs slightly slower, but they certainly do notice if the program crashes or malfunctions and understandably they are annoyed by crashes especially if they lose data.

A KL program can be optimized to improve its speed, for example by using vector processing commands instead of individual commands.  Invoking a single command that operates on multiple pieces of data (SIMD) is usually faster than multiple invocations of a single command that operates on a single piece of data (SISD).

Unlike KL, the C++ language has no standard/built-in support for vector processing commands/instructions.  Individual vendors of C++ compilers may support non-standard extensions to the language to provide this capability.

Optimizing a KL program is usually easier than optimizing a C/C++ program, and writing good quality KL source code is usually easier than writing good quality C/C++ source code.  Thus it is expected that a higher rate of KL programs will be well-written and optimized than C/C++ programs.

The user interface for KL programs is designed to be responsive.  The user interface of a program running locally should not feel slow or sluggish.

## Mathematics

Mathematicians have made a number of excellent contributions to computer science, however only basic mathematical understanding is required to make computer software in most cases (using Haxial Compiler or otherwise).  Understanding of mid-level mathematics is useful or required in some cases.  Advanced mathematics are unnecessary except in certain specific cases.

Understanding of advanced mathematics is certainly not a prerequisite for software engineering.  A person who has only a low level of mathematical skill should not be or feel discouraged from entering the field of software engineering (although they may be discouraged from some certain areas of software engineering).

Here are some examples where only basic mathematical understanding is required (usually):

- Word Processor
 E-Mail
 File Transfer
 Databases
 Spreadsheets
 Presentations
 Compiler
 Personal Info Manager
 Automated backup
 Remote access
 Using cryptographic algorithms

Here are some examples requiring advanced mathematical understanding:

- Creating cryptographic algorithms
 Creating audio, video, or photo compression algorithms
 Writing an encoder or decoder for an audio or video codec
 Advanced calculator

Some software algorithms are mathematical in nature, while others are more "mechanical" in nature.

In summary, advanced mathematics is non-essential to software development.  It is essential for some tasks, but is not essential fundamentally.  Therefore, whether or not you need to learn advanced mathematics depends on what type of software you will be making.  And if your software will need to include an operation that relies on advanced mathematics, you need to decide whether you will be making that part yourself or using a module that someone else has made.

It is important to realize that KL is a programming language NOT a mathematical language, and programming in KL is different to the normal field and rules of mathematics, and although some things may operate similarly in KL and normal mathematics, or at first glance may appear the same, they are NOT the same.

For example, the mathematical division expression "x ÷ y" (or x above y with a horizontal line between) is NOT accepted, valid, or supported in KL.  The nearest equivalent is the KL expression "x / y", but note that it does NOT have the same meaning as the mathematical expression "x ÷ y", although they do have similarity/overlap in operation/results.  In some cases, "x / y" produces the same result as the mathematical expression "x ÷ y", but in other cases it does not.

Likewise, mathematical multiplication expressions such as "2 × a × b" or "2ab" or "2(a)(b)" are not accepted in KL.  The nearest equivalent is the KL expression "2 \* a \* b", but it is not identical to mathematical multiplication.  The use of the different symbol/notation should serve as a reminder of this fact.

In mathematics, you can multiply a value by a fraction as in the mathematical expression "a × (x ÷ y)", but if you write "a \* (x / y)" in KL it does something similar but significantly different (there are overflow and rounding/truncation issues in programming), and the result will probably be unexpected to you if you think that programming is the same as mathematics.

When you perform math-like calculations in KL, the resulting answers are predictable and consistent but deliberately are NOT necessarily mathematically correct.  Rather they are correct according to the rules of KL, rules that are different to the rules of normal mathematics.  The rules governing calculations in KL are not problematic, unless you confuse programming with mathematics -- programming is not the same as mathematics!

Another difference is that in KL there is a concept of "commands" (procedures) not found in normal mathematics.  Commands are different to mathematical functions, although there are some similarities.  KL has both commands and functions as separate concepts.

In mathematics, you can indicate that a value is to be raised to the specified power using a superscript number, for example: 
      a6 
KL, not being a mathematical language or notation, does not accept superscript powers/exponents.  It is possible to calculate a power in KL, but because of practical considerations, it may or may not succeed, and the result may be an approximation or nearest-representable answer.

In mathematics an expression such as "a + b × 2 ÷ 3" is a theoretical construct or part of an equation whereas in programming "a + b \* 2 / 3" is a series of steps/operations to be performed/executed.

## Comments about the C and C++ languages

The C programming language was developed in 1972 by Dennis Ritchie at Bell Telephone Laboratories.  C was designed as a system implementation language, but has also been used for many application programs.

By modern standards, C is antique and underpowered.  It also suffers from being prone to crashes and security holes (it is easy to make mistakes when using C that cause crashes or security holes).

The C++ programming language is the C language plus a number of extensions developed by Bjarne Stroustrup beginning in 1979.  This extended version of C was named C++ in 1983.  It continued to be prone to crashes and security holes.

Note that Bjarne Stroustrup is NOT the creator of the C++ language.  Rather the C language was developed by Dennis Ritchie, and then Bjarne Stroustrup designed some extensions to it known as C++.  Thus Stroustrup is the creator of the extensions, not of the entire language, and not of the core or most important parts of the language.

A few of the C++ extensions to C are good ideas, and the others are mostly rubbish or unnecessary/unhelpful complication.  C++ has been a popular programming language, however the popularity of C++ was in fact mostly the popularity of C not C++.

A quote of Bjarne Stroustrup follows.  This quote helps reveal that C++ is a poorly designed language:

> "I designed and repeatedly taught a freshman programming course at Texas A&M; University. I use standard library features, such as string, vector, and sort, from the first week. I don't emphasize STL \[Standard Template Library\]; I just use the facilities to have better types with which to introduce the usual control structures and programming techniques. I emphasize correctness and error handling from day 1. I show how to build a couple of simple types in lecture 6 (week three). I show much of the mechanisms for defining classes in lectures 8 and 9 together with the ways of using them. By lecture 10 and 11, I have the students using iostreams on files. By then, they are tired, but can read a file of structured temperature data and extract information from it. They can do it 6 weeks after seeing their first line of code. I emphasize the use of classes as a way of structuring code to make it easier to get right. After that comes graphics, including some use of class hierarchies, and then comes the STL. Yes, you can do that with complete beginners in a semester."
> -- "An Interview with Bjarne Stroustrup", James Buchanan, Dr. Dobb's Journal, 27 March 2008.

Stroustrup says that it takes him 6 weeks to teach a beginner how to read a file of structured data and "by then, they are tired".  6 weeks!  42 days!  This is such a basic task, yet it takes 6 weeks to teach it in C++, a surprisingly long amount of time for such a basic task.  In a sensibly designed language, this basic task can be taught within a few days (or at most half the time that Stroustrup suggests), and without making the student "tired".  This highlights the bad design of C++.

Furthermore, Stroustrup appears to think that 6 weeks is an impressively short amount of time to teach that task, demonstrating that he has a poor understanding of modern software engineering.

C++ does not have any standardized networking or graphics capabilities.  Various third parties have created their own differing/unique networking and graphics libraries for others to use (some for free, some for a fee), but the C++ language itself has no standard ability for networking or graphics.

In 2008, the C++ Standards Committee added even more obscure and rarely helpful features to C++, such as "lambda functions" and "closures", while ignoring essential features such as networking and graphics.  "Lambda functions" and "closures" do not make a useful real-world program, whereas obviously networking and graphics capabilities do.  This demonstrates that the C++ committee has insane priorities, and a poor understanding of real-world practical software engineering.

Like nearly all programming languages, C++ uses words from the English language for keywords and standard function names.  Not only do the designers of C++ have a poor understanding of how to make a sensible programming language, they also appear to have a poor understanding of the English language, despite being English speakers.

For example, imagine you have an array/vector of items, and you want to add an item to it at the end, and you are writing a function/command to do that.  What name would you choose for the function/command that adds an item to the array?  Most likely you would name it "Add" or "Append".  Those are sensible choices for the name, and they demonstrate an understanding of English.

However in C++, the function is NOT named "Add" or "Append".  Instead it is obscurely named "push\_back"!  This suggests that the designers of C++ have a poor understanding of English, or that they have some sort of mental difficulties with English, or perhaps a touch of Down Syndrome.

Now what if you wanted to make a function/command that removes the last item from an array?  Obviously a sensible name would be "RemoveLast" or "remove\_last".  However in C++, they again seem to struggle with their comprehension of English -- the name is "pop\_back".  In a desperate and weak attempt to justify this obscure name, someone might say that "pop" is meant to be the opposite of "push", but no, in English the opposite of "push" is actually "pull".

Another example:  C++ has an array/vector function named "empty".  Does that mean it empties the array (removes all items), or does it just report whether the array is empty?  The name "empty" gives no clue either way.  The "empty" function in C++ actually reports whether the array is empty, thus a better name would be "IsEmpty" or "is\_empty".

This suggests that the designers of C++ do not understand the English grammar concepts of adjectives (descriptive words) versus verbs (action words).  The phrase "Empty the array" is using "empty" as a verb.  The phrase "Is the array empty?" is using "empty" as an adjective.  The C++ function "empty" is named as if the designers lacked an understanding of the difference between an adjective and a verb.

C++ compilers tend to give bad error messages when the programmer makes a mistake.  For example, consider the following C++ program:

```
#include <iostream>
#include <vector>
using namespace std;
int main()
{
    vector<int> aList;
    aList.insert(10);	/* this is a mistake */
    /* correct code is:  aList.insert(aList.begin(),10); */
    return 0;
}
```

When that is compiled using GCC 4, it produces this hideous and unhelpful error message:

> `stltest.cpp: In function 'int main()': 
> stltest.cpp:9: error: no matching function for call to 'std::vector<int, std::allocator<int> >::insert(int)' 
> /usr/lib/gcc/i486-linux-gnu/4.0.3/../../../../include/c++/4.0.3/bits/vector.tcc:93: note: candidates are: typename std::vector<_Tp, _Alloc>::iterator std::vector<_Tp, _Alloc>::insert(__gnu_cxx::__normal_iterator<typename _Alloc::pointer, std::vector<_Tp, _Alloc> >, const _Tp&) [with _Tp = int, _Alloc = std::allocator<int>] 
> /usr/lib/gcc/i486-linux-gnu/4.0.3/../../../../include/c++/4.0.3/bits/stl_vector.h:657: note: void std::vector<_Tp, _Alloc>::insert(__gnu_cxx::__normal_iterator<typename _Alloc::pointer, std::vector<_Tp, _Alloc> >, size_t, const _Tp&) [with _Tp = int, _Alloc = std::allocator<int>]`

[\[Documentation main page\]](.)
