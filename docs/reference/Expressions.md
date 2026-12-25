---
source_file: Expressions.html
original_url: http://www.haxial.com/products/compiler/docs/expressions.html
wayback_capture_url: https://web.archive.org/web/20090105162657/http://www.haxial.com/products/compiler/docs/expressions.html
wayback_capture_timestamp: 20090105162657
note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/.
---

*The Haxial Programming Language*

# Expressions

When you invoke any command, for each parameter of the command you can supply an expression (except where expressions are disallowed).  An expression is usually an arithmetic calculation (but other types of expressions are also possible).  The calculated/evaluated result of the expression is passed to the command.

An expression consists of invocations of functions.  A function accepts a number of operands, does something with them, and then returns a new value (the result/answer).  A function always has exactly 1 return value (but it is possible for the single return value to contain multiple components).  The return value or result of a function can be supplied as an operand to another function, creating a hierarchy of function invocations.

Expressions are written in a style of prefix notation by default.  Infix notation with symbol operators can optionally be used as shortcut syntax in some cases.  Shortcuts will be explained in more detail further ahead.

To add 2 numbers together using the normal/default form of expression, the expression is written like this:

```
Add[56, 89]
```

"Add" is the name of a function.  "56" is the first operand, and "89" is the second operand.  Commas are used to separate operands.  The square brackets mark the beginning and end of the operands for this function.  No whitespace characters are permitted to be present between the function name and the open-square-bracket character, however they can be present within the brackets.

Each operand can be a literal number, the name of a variable, or another function to calculate first.  In the following example, 56 is added with the result of 89 multiplied by 3.

```
Add[56, Mul[89, 3]]
```

In the following example, 56 is multiplied by 4, and 89 is multiplied by 3, and those 2 products are added together.

```
Add[Mul[56,4], Mul[89,3]]
```

An operand in an expression can be one of these:

- A constant value specified literally.
- A constant value specified by name (a named constant or enumeration value).
- A local variable (a variable in the current Command Implementation).
- A variable/attribute in a record instance (attribute name must be specified along with a local reference variable containing a reference to the record instance).
- A parameter variable (one of the parameters of the current Command Implementation).

In mathematics and computer science, the arity of a function/operator/operation is the number of operands or incoming values.  For example, the arity of the addition function is 2 because 2 numbers are added together to form a result.  The arity of the "not" function is 1 because 1 value is toggled between true and false and returned as the result.

An arity of zero is possible.  For example, the number 56 or a name representing the number 56 can be thought of as a function that has zero operands, and simply returns the value 56 (its own value).  Zero-arity functions are required to be written without square brackets.

This prefix-style expression syntax was chosen as the normal/main expression syntax because it supports functions/operators of any arity (any constant number of operands), and also variadic funtions (varying number of operands), and can therefore be considered a "universal" or "all-powerful" expression syntax.  Whereas infix notation (for example) supports only functions/operators with an arity of 2.

## Variadic Functions

The "Add" function is variadic, meaning that it can accept a varying number of operands (minimum 2).  All the operands are added together.   For example, the following 2 expressions are equivalent.

```
Add[Add[1, 2], 3]
Add[1, 2, 3]
```

Other functions are also variadic, if it makes sense and is useful for them to be variadic.  The "Min" (return lowest) and "Max" (return highest) functions are variadic, for example the following will evaluate to whichever of the 4 specified variables contains the lowest number:

```
Min[a,b,c,d]
```

## Unary Prefix Shortcut

If a function accepts only 1 operand, then the square brackets can optionally be omitted, as a shortcut.  For example, the following 2 expressions are equivalent:

```
Not[x]
Not x
```

Likewise, the following 2 expressions are also equivalent:

```
Not[Equal[a,b]]
Not Equal[a,b]
```

And these 2 expressions are equivalent:

```
Not[EqualNull[v]]
Not EqualNull v
```

And these 2 expressions are equivalent:

```
Not[a] && b
Not a && b
```

This shortcut happens to be especially convenient for variable/attribute type expressions (expressions that specify the type of a variable or attribute).

If a function is variadic and the square brackets are omitted, it becomes non-variadic (assumes a default number of operands).

## Symbol Infix Shortcut

All functions have a name.  Some functions have a symbol in addition to their name.  Functions with a symbol can optionally be written in infix notation, as a shortcut.  For example, the following 2 expressions are equivalent:

```
Add[56, 89]
56 + 89
```

Another example, consider a calculation where you want to start with the variable "a", then multiply by "b", then divide by "c", then add "d", then subtract "e".  The following 2 equivalent expressions perform that calculation:

```
Sub[Add[Div[Mul[a, b], c], d], e]
a * b / c + d - e
```

When using the infix shortcut, there is no operator precedence.  The expression is evaluated in the order that it appears (simply left to right).  Multiplication and division are NOT evaluated ahead of addition and subtraction.  If you disagree with this behavior, then read the [Operator Precedence](http://www.haxial.com/products/compiler/docs/oper-prec.html) section for the reasoning behind this design decision.

The order of operations in an infix expression can be changed by inserting round brackets (parentheses).  They group/isolate a sub-expression.  If writing an expression in the prefix style, round brackets are unnecessary.  The following 2 expressions are equivalent:

```
n + (a * b)
Add[n, Mul[a,b]]
```

Round brackets can be nested.  The following 2 expressions are equivalent:

```
a + ((b / 2) * (c / 2))
Add[a, Mul[Div[b,2], Div[c,2]] ]
```

The compiler analyzes expressions and removes any unnecessary round brackets, reordering/rearranging the expression if necessary to achieve the minimally-bracketed form.

The infix and prefix styles can be mixed, meaning they can both be used in the same expression.  The following 2 expressions are equivalent:

```
Div[a * b, 100]
Div[Mul[a,b], 100]
```

And these 2 are equivalent:

```
56 + Div[89,14]
Add[56, Div[89,14]]
```

And these 2 are equivalent:

```
a + b / Add[x,y*(6/3)] - (52 * Sub[34,1])
Sub[Div[Add[a,b], Add[x,Mul[y,Div[6,3]]]], Mul[52,Sub[34,1]]]
```

All function invocations using a symbol accept exactly 2 operands.  If the function is variadic, it becomes non-variadic when specified by symbol.  Infix notation only works with exactly 2 operands whereas the default prefix style supports any number of operands.

A function symbol can consist of 1 or more symbolic (non-alphabetic) characters.  Adjacent symbol characters (without whitespace characters between them) other than brackets are grouped together and considered to be a single symbol operator (allowing for multi-character symbol operators).  Whitespace, alphabetic, numeric digit characters, and underscore separate symbol operators.  Adjacent bracket characters (round, square, or curly) are not grouped together, they are always considered to be separate 1-character symbol operators.

| Name | Symbol |
| --- | --- |
| `Add` | `+` |
| `Sub` | `-` |
| `Mul` | `*` |
| `Power` | `**` |
| `Div` | `/` |
| `DivRem` | `%` |
| `Less` | `<` |
| `Greater` | `>` |
| `LessEqual` | `<=` |
| `GreaterEqual` | `>=` |
| `Equal` | `==` |
| `NotEqual` | `!=` |
| `Same` | `==#` |
| `NotSame` | `!=#` |
| `LessPtr` | `<#` |
| `GreaterPtr` | `>#` |
| `LessEqualPtr` | `<=#` |
| `GreaterEqualPtr` | `>=#` |
| `And` | `&&` |
| `NotAnd` | `!&&` |
| `Or` | `\|\|` |
| `NotOr` | `!\|\|` |
| `Minimum` | `<?` |
| `Maximum` | `>?` |
| `BitOr` | `\|` |
| `BitXor` | `^` |
| `BitAnd` | `&` |
| `BitClear` | `&~` |
| `BitShiftUp` | `<<` |
| `BitShiftDown` | `>>` |

Having a reasonably small number of symbols is convenient.  Having a large number of symbols would make the source code difficult to read, and it would be easy to forget the meaning of symbols.  Thus the number of symbols should be kept reasonably low.

If you wonder why a double equals sign ("==") is used for the "Equal" function and not a single equals sign ("="), then consider the difference between making 2 things equal versus testing/checking if 2 things are equal.  Assignment versus equality.  In mathematics and general usage, "a=b" normally means that "a" is assigned the value of "b" ("a" is made equal to "b").  The "Equal" function determines if its 2 operands are equal (without changing them), thus a double equals sign was chosen to mean equality testing, as distinguished from the single equals sign normally meaning assignment.

## Functions

None of these functions modify any of their operands (no side-effects).  Rather they return a value.

Some of the functions have a long/full name, and a short/abbreviated name.  Either can be used.

<table class="MiscTable">
<tbody><tr><th>Function</th><th>Description</th></tr>

<tr><td class="Code">Add[a, b, ...]</td><td>Returns the sum (addition) of all the operands.</td></tr>
<tr><td class="Code"><nobr>AddProd[n, a, b]</nobr></td><td>Equivalent to Add[n, Mul[a, b]].  May optimize by using fused-multiply-add instruction.</td></tr>
<tr><td class="Code">Sub[a, b, ...]</td><td>Each operand is subtracted by the next (or from the previous) to form the result.</td></tr>
<tr><td class="Code">SubRev[b, a]</td><td>SubRev[b,a] is same as Sub[a,b].  May be used to avoid round brackets.  May be used by an optimizer.</td></tr>
<tr><td class="Code">Dif[a, b]</td><td>Subtract then force positive. Works correctly with unsigned math without underflowing. Equivalent to <nobr>If[a&gt;b, a-b, b-a]</nobr>.</td></tr>
<tr><td class="Code">Mul[a, b, ...]</td><td>Returns the product (multiplication) of all the operands.</td></tr>
<tr><td class="Code">MulDiv[a, n, d]</td><td>Returns the first operand multiplied by the second operand (using double-precision math) then divided by the third operand. Equivalent to multiplying by a fraction or ratio.</td></tr>
<tr><td class="Code">Div[a, b, ...]</td><td>Returns the first operand divided by every subsequent operand.</td></tr>
<tr><td class="Code">DivRev[b, a]</td><td>DivRev[b,a] is same as Div[a,b]. May be used to avoid round brackets.  May be used by an optimizer.</td></tr>
<tr><td class="Code">DivRem[a, b]</td><td>Returns the remainder of dividing the first operand by the second.</td></tr>
<tr><td class="Code">DivRemRev[b, a]</td><td>DivRemRev[b,a] is same as DivRem[a,b]. May be used by an optimizer.</td></tr>
<tr><td class="Code">Power[a, b]<br>Pow</td><td>Returns the first operand raised to the power of the second operand.</td></tr>
<tr><td class="Code">PowerRem[a, b, m]<br>PowRem</td><td>The first operand raised to the power of the second operand, then the remainder of division by the third operand, calculated as 1 step not 2.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">InvSign[n]</td><td>If operand is positive, return it as negative, else if operand is negative, return it as positive.  Equivalent to Sub[0,n].</td></tr>
<tr><td class="Code">ForcePos[n]</td><td>If operand is negative, return it as positive, else return it unchanged (result is always positive). aka "absolute value". Equivalent to <nobr>If[n&lt;0, 0-n, n]</nobr>.</td></tr>
<tr><td class="Code">ForceNeg[n]</td><td>If operand is positive, return it as negative, else return it unchanged (result is always negative). aka "negative absolute".  Equivalent to <nobr>If[n&gt;0, 0-n, n]</nobr>.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code"><nobr>Maximum[a, b, ...]</nobr><br>Max</td><td>Returns whichever of the operands is the highest number.</td></tr>
<tr><td class="Code">Minimum[a, b, ...]<br>Min</td><td>Returns whichever of the operands is the lowest number.</td></tr>
<tr><td class="Code">Clamp[n, lo, hi]</td><td>Return the first operand constrained to the range specified by the second and third operands (minimum and maximum).  Equivalent to <nobr>Min[Max[n, lo], hi]</nobr>.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">Equal[a, b, ...]<br>EQ</td><td>True if all the operands are identical.  If an operand is a reference or pointer, its target is accessed and compared.  If all the operands are references or pointers, same as EqualTarget[].</td></tr>
<tr><td class="Code">NotEqual[a, b]<br>NEQ</td><td>Shortcut for Not[Equal[a,b]]</td></tr>
<tr><td class="Code">EqualZero[n]<br>EQZ</td><td>Shortcut for Equal[n,0]</td></tr>
<tr><td class="Code">NotEqualZero[n]<br>NEQZ</td><td>Shortcut for Not[Equal[n,0]].  Converts an integer to a boolean.</td></tr>
<tr><td class="Code">Less[a, b, ...]<br>LT</td><td>True if the first operand is less than the second.  Or true if the operands are descending.</td></tr>
<tr><td class="Code">Greater[a, b, ...]<br>GT</td><td>True if the first operand is greater than the second.  Or true if the operands are ascending.</td></tr>
<tr><td class="Code">LessEqual[a, b, ...]<br>LTE</td><td>True if the first operand is less than or equal to the second.  Or true if the operands are descending or equal.</td></tr>
<tr><td class="Code">GreaterEqual[a, b, ...]<br>GTE</td><td>True if the first operand is greater than or equal to the second.  Or true if the operands are ascending or equal.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">Or[a, b, ...]</td><td>True if any or all of the operands are true.</td></tr>
<tr><td class="Code">Xor[a, b, ...]</td><td>True if an odd number of the operands are true and the rest are false. False if an even number of the operands are true and the rest are false.</td></tr>
<tr><td class="Code">NotOr[a, b, ...]<br>Nor</td><td>False if any of the operands are true, or true if they are all false.</td></tr>
<tr><td class="Code">And[a, b, ...]</td><td>True if all the operands are true.</td></tr>
<tr><td class="Code">NotAnd[a, b, ...]<br>Nand</td><td>True if any of the operands are false, or false if they are all true.</td></tr>
<tr><td class="Code">Not[a, ...]</td><td>True if all the operands are false.</td></tr>
<tr><td class="Code">True<br>true</td><td>Zero-arity function. Provides the boolean value true. True can be used to be mean "yes", "on", "exists", etc.</td></tr>
<tr><td class="Code">False<br>false</td><td>Zero-arity function. Provides the boolean value false. False can be used to be mean "no", "off", "nonexistent", etc.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">BitOr[a, b, ...]<br>BOr</td><td>Bitwise OR all the operands together.</td></tr>
<tr><td class="Code">BitXor[a, b, ...]<br>BXor</td><td>Bitwise XOR all the operands together.</td></tr>
<tr><td class="Code">BitAnd[a, b, ...]<br>BAnd</td><td>Bitwise AND all the operands together.</td></tr>
<tr><td class="Code">BitClear[a, b, ...]<br>BClr</td><td>Like BitAnd but instead of preserving those bits, it clears them. Equivalent to <nobr>BitAnd[a, BitInvert[b]]</nobr>.</td></tr>
<tr><td class="Code">BitShiftUp[n, cnt]<br>BShUp</td><td>Shift the first operand up/left by the number of bits specified by the second operand.</td></tr>
<tr><td class="Code">BitShiftDown[n, cnt]<br>BShDwn</td><td>Shift the first operand down/right by the number of bits specified by the second operand.</td></tr>
<tr><td class="Code">BitInvert[n]<br>BInvert</td><td>Invert all the bits in the operand. 0 bits become 1, and 1 bits become 0.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">If[cond, t, f]</td><td>If first operand is true, return second operand, else return third operand.</td></tr>
<tr><td class="Code">IfNot[cond, f, t]</td><td>If first operand is false, return second operand, else return third operand.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">Null<br>null</td><td>Zero-arity function. Provides the value null.  Null is often used to indicate/represent a missing, unspecified, undefined, unknown, or unsupplied value.</td></tr>
<tr><td class="Code">Omit</td><td>Zero-arity function.  Used to explicitly indicate that a parameter value is to be omitted and the default value should be used.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">Unchecked[expr]</td><td>Returns the sub-expression with its functions changed to unchecked versions, where applicable.  Does not override a nested "Checked" function.  Unchecked meaning not checking for arithmetic overflow/underflow.</td></tr>
<tr><td class="Code">Checked[expr]</td><td>Returns the sub-expression with its functions changed to checked versions, where applicable.  Does not override a nested "Unchecked" function.  Checked meaning checking for arithmetic overflow/underflow.</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">IsEmpty[a]</td><td>Returns true if the specified text or array attribute (or other applicable type) is empty.  The parameter can be a reference or the attribute directly.</td></tr>
<tr><td class="Code">NotEmpty[a]</td><td>Shortcut for Not[IsEmpty[a]].</td></tr>
<tr><td class="Code">GetSize[a]</td><td>Returns size of the specified text attribute (or other applicable type).  The parameter can be a reference or the attribute directly.</td></tr>
<tr><td class="Code">GetCount[a]</td><td>Returns item count of the specified array attribute (or other applicable type).  Parameter can be reference or attribute.</td></tr>
<tr><td class="Code">GetMaxSize[a]</td><td>Returns maximum size of the specified text attribute (or other applicable type).  Parameter can be reference or attribute.</td></tr>
<tr><td class="Code">GetMaxCount[a]</td><td>Returns maximum item count of the specified array attribute (or other applicable type).  Parameter can be reference or attribute.</td></tr>

</tbody></table>

Functions for working with references are described in the [References](http://www.haxial.com/products/compiler/docs/references.html) section of the documentation.

Functions for working with pointers are described in the [Pointers](http://www.haxial.com/products/compiler/docs/pointers.html) section of the documentation.

Extra mathematical functions:

<table class="MiscTable">
<tbody><tr><th>Function</th><th>Description</th></tr>

<tr><td class="Code">IntegerPart[n]</td><td>Gives the integer part of the operand.  Frex 2.6 yields 2.</td></tr>
<tr><td class="Code">FractionalPart[n]</td><td>Gives the fractional part of the operand.  Frex 2.6 yields 0.6.</td></tr>
<tr><td class="Code">RoundToIntegral[n]<br>RndToInt</td><td>Round number to nearest integral number.</td></tr>
<tr><td class="Code">RoundDownToIntegral[n]<br>RndDownToInt</td><td>Round number down to integral number. aka "floor".</td></tr>
<tr><td class="Code">RoundUpToIntegral[n]<br>RndUpToInt</td><td>Round number up to integral number. aka "ceil".</td></tr>

<tr><td class="Separator" colspan="2"> </td></tr>
<tr><td class="Code">SquareRoot[n]<br>Sqrt</td><td>Gives the square root of the operand.</td></tr>
<tr><td class="Code">CubeRoot[n]<br>Cbrt</td><td>Gives the cube root of the operand.</td></tr>
<tr><td class="Code">Sine[n]<br>Sin</td><td>The sine of the operand. Operand in radians.</td></tr>
<tr><td class="Code">Cosine[n]<br>Cos</td><td>The cosine of the operand. Operand in radians.</td></tr>
<tr><td class="Code">Tangent[n]<br>Tan</td><td>The tangent of the operand. Operand in radians.</td></tr>
<tr><td class="Code">Logarithm[n, b]<br>Log</td><td>Second operand is log base.</td></tr>
<tr><td class="Code">NaturalLogarithm[n]<br>NatLog</td><td>Logarithm with "e" as base.</td></tr>
<tr><td class="Code">EPower[n]</td><td>Calculate "e" (natural log base) to the power of the operand.</td></tr>
<tr><td class="Code">GreatestCommonDivisor[a, b]<br>GCD</td><td>Get the greatest common divisor of the 2 operands.</td></tr>

</tbody></table>

## Setting a Variable

A variable can be set to the result of an expression using the "Set" (or "set") command.  The first parameter to the "Set" command is the variable to set.  The second parameter is the expression.  For example:

```
Set res, Add[Sub[a, b], c];
Set res, a - b + c;
```

The variable being set can be used in the expression, as in the following 2 non-equivalent examples.  The value of "res" used in the expression is the value of "res" before it is changed by the "Set" command.

```
Set res, a - b + res;
Set res, res * 2 + n;
```

## Invert Sign (Negate)

To invert the sign of a variable (also known as "negate"), use the "InvSign" function.  If the operand is positive, it is returned as negative, else if the operand is negative, it is returned as positive.

The "InvSign" function has no corresponding symbol shortcut.  "-" is the symbol shortcut for the "Sub" (Subtract) function and is not shared with "InvSign".

"-" can be used for subtraction and also to specify a literal negative number.  If being used for subtraction, then if the second operand (the right-side operand) is a literal number, then there must be whitespace present between the subtract operator ("-") and the literal number ("a - 3" not "a-3").  If being used to specify a literal negative number, then there must be NO whitespace between the "-" and the digits of the number ("-3" not "- 3").

Problems with the idea of using "-" to invert the sign of a variable:

1. It looks like the variable/value is being made into a negative number, whereas actually the sign is being inverted and the result may be positive despite the presence of the negative sign.
2. It is already being used for the subtract function.
3. It would introduce an inconsistency into the language because "-" as negate would act as a prefix operator whereas normally symbols act as infix operators (and the nearest equivalent to infix for a unary operator is actually postfix not prefix).

## Differences Between Functions and Commands

Functions and commands have similarities, but are different.

- Functions are encouraged to be purely functional (referentially transparent), meaning causing no side-effects.  Whereas commands often have side-effects.
- Functions must have a single return value.  Commands can return/output multiple separate values or none at all.
- Functions are analogous to mathematical functions (functions as defined in the field of mathematics).  Commands do not really have a mathematical equivalent.
- A function invocation can contain other function invocations for operands, whereas a command invocation cannot contain other command invocations (although the Command Implementation does).
- Command invocations are organized as a linear/sequential/flat list (with conditionally skippable sections), whereas function invocations are organized as a hierarchy/tree with a base/root node. Thus command invocations are terminated and separated with the semicolon character, forming a list of invocations rather than a hierarchy of invocations.
- Functions can be used/invoked within expressions.  Commands cannot be used/invoked within expressions.
- Functions cannot be used/invoked outside of (or without) an invocation of a command.  Commands can be invoked without use of functions.

[\[Documentation main page\]](Haxial Compiler Documentation.md)
