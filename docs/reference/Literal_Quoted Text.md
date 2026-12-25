---
source_file: Literal_Quoted Text.html
original_url: http://www.haxial.com:80/products/compiler/docs/literal-text.html
wayback_capture_url: https://web.archive.org/web/20090218070018/http://www.haxial.com:80/products/compiler/docs/literal-text.html
wayback_capture_timestamp: 20090218070018
note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/.
---

*The Haxial Programming Language*

# Literal/Quoted Text

Sometimes when writing a program, it is necessary to include a piece of text that the program will use.  The program might display the piece of text to the user, or store it in a file, or send it across a network, or some other action.  The piece of text can be written directly into the source code by enclosing it in double quotation marks, for example:

```
"Hello, world!"
```

The quotation marks are not included in the actual/produced text.  Text in double quotation marks is equivalent to a variable of the following type, a read-only reference to read-only constant-size text ("read-only" means capable of being read/used but not modified).  "n" represents the size of the text (the size is related to the number of characters in the text).

```
ReadOnly[Ref[ReadOnly[ConstantSize[TText, n]]]]
```

Because the quoted text acts as a read-only text variable, the quoted text can be used with commands that accept text variables.  For example, consider the "MText.Set" command.  It sets the contents/value of a text variable to whatever text you want.  It has 2 parameters.  Both parameters are references to text variables.

The first parameter is the text variable to set, and the second parameter is some other text variable that the first text variable should be set to.  In other words, the first parameter is the destination text variable, and the second parameter is the source text variable, and the source is copied into the destination.  The type of the second parameter is:

```
Ref[ReadOnly[TText]]
```

And that type is compatible with the aforementioned type of quoted text.  Therefore, it is possible to do the following:

```
var message, TText;
var greeting, TText;
MText.Set message, "Hello, world!";
MText.Set greeting, message;
```

Note how the quoted text is behaving like a read-only variable containing text.

In some other programming languages, the name "string" is used to mean text.  In KL, the name "string" is NOT used.  Using the name "string" for text does not make much sense.  Call it what it is!  Therefore in KL a variable containing text is called a text variable, not a string variable.

## Specifying Characters by Name

You might wonder, considering that a piece of text in the source code is required to be enclosed in quotation marks, what happens if you want a quotation mark to appear in the text?  It is possible to do this, but the quotation mark in the text cannot be written directly (because a quotation mark would cause the compiler to end the quoted text sequence).  Instead the quotation mark must be specified by name, not written directly.

In the following example, the compiler will replace each <quot> with a quotation mark character:

```
"Delete the file <quot>Bestiality.mpg<quot> permanently?"
```

Other characters can also be specified by name, such as the ampersand character (a character name listing is provided further ahead).  The following 2 examples produce exactly the same text:

```
"Smith <amp> Wesson"
"Smith & Wesson"
```

The character names are case-sensitive.  For example, "<AMP>" is invalid (there is a character named "amp" but no character named "AMP").  Also note that some characters exist in 2 versions, an uppercase version, and a lowercase version, and both versions have the same character name except with different capitalization.  For example, <agrave> produces the lowercase "a" with grave mark (à), while <Agrave> produces the uppercase "A" with grave mark (À).

If you use a character name that is unknown to the compiler, the compiler will display an error message telling you that it does not recognize the character name.  The following examples are all invalid:

```
"Invalid <nachos> character"
"Invalid <foo  bar> character"
"Empty char name <> test"
"Empty char name < > test"
```

The following characters cannot appear literally/directly in a quoted text sequence, because they would make the source code confusing, ambiguous, unreliable, or disruptive to the compiler.  If you want one of these characters to be included in the produced text, you must specify it by name not literally.

| Name | Number | Description |
| --- | --- | --- |
| `quot` | `0x0022` | Double quotation mark. |
| `lt` | `0x003C` | Less-than symbol. |
| `gt` | `0x003E` | Greater-than symbol. |
| `lcbra` | `0x007B` | Left curly bracket/brace. |
| `rcbra` | `0x007D` | Right curly bracket/brace. |
| `br` | `0x000A` | Line break. |
| `crtn` | `0x000D` | Carriage return. |
| `tab` | `0x0009` | Horizontal tab. |
| `` | `0x0060` | Grave accent. |

The apostrophe character (also known as single quotation mark) can appear literally in a quoted text sequence enclosed in double quotation marks, without having to specify it by name.  For example:

```
"Sorry I'm late, I'll leave early to make up for it."
```

Quoted text cannot directly include a line break in the source code.  For example, the following is invalid:

```
"First line
Second line"
```

Instead the line break must be specified by name:

```
"First line<br>Second line"
```

Or using the concatenation feature (described ahead):

```
"First line<br>"
"Second line"
```

## Concatenation

If there are multiple quoted text sequences with nothing between them other than whitespace, they are concatenated together with NO extra characters inserted between (the whitespace is ignored).  For example:

```
"test" "ing"
```

Is equivalent to:

```
"testing"
```

Another example:

```
"pine"
"apple"
```

Is equivalent to:

```
"pineapple"
```

NOT to:

```
"pine<br>apple"
```

The main purpose of this concatenation feature is to allow long pieces of text to be written on multiple lines, without including those line breaks in the produced text, and without introducing ambiguity as to whether line breaks are to be included in the produced text.  For example, a long paragraph can be written on multiple lines using this concatenation feature.  This is useful to avoid a ridiculously long line when the source code is being displayed/edited in a text editor that is not using soft-wrapping.

Whitespace characters can be normal space, line break, or tab.  The number of whitespace characters between the quoted text sequences can be zero or more.

## Comments in Quoted Text

The following is invalid, and is rejected by the compiler:

```
"test{comment}text"
```

Following is a valid way of having a comment inside quoted text, utilizing the aforementioned concatenation feature.  1 or more comments can appear between the quoted text sequences (with or without whitespace) without disrupting the concatenation.

```
"test"{comment}"text"
```

That is equivalent to:

```
"testtext"
```

Or if you wanted the curly brackets included in the produced text, then specify the curly bracket characters by name:

```
"test<lcbra>comment<rcbra>text"
```

## Specifying Characters by Number

In a quoted text sequence in source code, characters can be specified literally, by name, or by number.  Only some characters can be specified by name, and only some literally, but all can be specified by number.  The following 3 examples produce exactly the same text:

```
"Smith <amp> Wesson"  {by name}
"Smith <#26> Wesson"  {by number}
"Smith & Wesson"      {literally}
```

To specify a character by number, it is the same as specifying a character by name except replace the name with a hash (#) followed by the Unicode number of the character in hexadecimal, with or without leading zeros.  Only hexadecimal digits (0-9,A-F,a-f) are permitted after the hash (#).  The number must have a minimum of 1 hexadecimal digit and a maximum of 8 hexadecimal digits (32 bits) including leading zero digits.

The following 2 examples produce exactly the same text, containing the Greek capital letter Omega:

```
"<Omega> watches are low-tech antiques."
"<#03A9> watches are low-tech antiques."
```

Usually characters are specified by name in preference to number, but if the compiler does not have a name for the desired character, then it must be specified by number instead.

Note that <#A9> (for example) does NOT mean insert a byte (8 bits) containing the value 0xA9.  Rather it means insert the Unicode character number 0xA9 (in this case, 0xA9 is the Copyright character).  The quoted text sequence "<#A9>" actually produces text 2 bytes in size, because in both the Unicode UTF8 and UTF16 text encodings, the Unicode character number 0xA9 is encoded using 2 bytes.

When a character is specified by number, the compiler inserts the character regardless of whether any actual character/symbol is assigned to that number (defined for that number) in the Unicode standard, and regardless of whether any font contains graphics for that character number.

The "null" character (character number zero) can be inserted using <#0>.  Text variables are NOT null-terminated, therefore the presence of a null character in a text variable has no special effect.  However, the text containing a null character might disrupt a program written in a programming language that does use null-termination (such as C/C++), if the text is transmitted/conveyed to that program.

## Configured Literal Text Sequences

Consider the situation of writing a program where you want to embed pieces of text containing many characters that are required to be written by name, such as the "<" and ">" characters.  For example, the HTML language uses "<" and ">" characters extensively.  However literal/quoted text sequences in KL also use "<" and ">", so to include a snippet of HTML in KL source code requires writing those characters by name.  This becomes rather messy if those characters must be used frequently.

For example, imagine you wanted to embed this piece of HTML text into the source code of your KL program:

```
<A HREF="docs/">Documentation</A>
```

To write it in KL source code in literal/quoted text in the normal manner, the less-than ("<"), greater-than (">"), and quotation mark characters must be specified by name:

```
"<lt>A HREF=<quot>docs/<quot><gt>Documentation<lt>/A<gt>"
```

That quickly becomes confusing/tedious/unreadable for a large amount of HTML.  Fortunately KL has a feature known as configured literal text, allowing the above to be written in source code as:

```
~~"" ~"<A HREF="docs/">Documentation</A>"~
```

There are 2 parts to that.  The first part begins with tilde + tilde + quote and ends with quote, and it sets the text configuration.  It is empty in the above example.  Here is a non-empty example of setting the text configuration:

```
~~"crtn br,lsbra,rsbra"
```

That is not making a text sequence.  Rather it is setting the configuration for all following configured literal text sequences.  It consists of 3 parameters separated by commas.  The first parameter specifies the character(s) to use for line breaks.  The second parameter specifies the character(s) to use to begin a special character sequence. The third parameter specifies the character(s) to use to end a special character sequence.  The characters must be specified by name or hexadecimal number, with numbers prefixed with "#".  Thus the above is setting the configuration to this:

- Replace line breaks with 2 characters, the carriage return and linefeed characters ("crtn br").
- Use left-square-bracket ("lsbra") to begin a special character sequence (for specifying a character by name or number).
- Use right-square-bracket ("rsbra") to end a special character sequence.

After setting the text configuration, you can write one or more text sequences that use the last configuration.  To specify that a literal text sequence should use the last configuration, begin it with tilde + quote and end it with quote + tilde.  For example:

```
~"<A HREF="docs/">DocuCaf[eacute]</A>"~
```

That source code (assuming use of the aforementioned example configuration) is equivalent to the following source code that does not use text configurations.  The following should be written all on 1 line:

```
"<lt>A HREF=<quot>docs/<quot><gt>DocuCaf<eacute><lt>/A<gt>"
```

A configured literal text sequence beginning with tilde + quote can contain the following characters literally without having to specify them by name:  Quotation mark (0x0022), less-than (0x003C), greater-than (0x003E), left curly bracket (0x007B), right curly bracket (0x007D), grave (0x0060).  Except that if the quotation mark is to be immediately followed by a tilde (0x007E), then the quotation mark must be specified by name because a quotation mark + tilde is interpreted as the end of the text sequence as previously explained.

Like a normal literal text sequence, a configured literal text sequence beginning with tilde + quote can only contain line break and tab characters if they are specified by name.  However, a special multiple-line sequence is also supported, and it does allow the use of line breaks and tabs without specifying them by name.  A multiple-line sequence begins with tilde + dash + dash + dash + quote and ends with the reverse of that.  For example:

```
~---"
<HTML>
<TITLE>Main Page</TITLE>

<UL>
<LI><A HREF="dl/">Downloads</A>
<LI><A HREF="docs/">Documentation Caf[eacute]</A>
<LI><A HREF="contact/">Contact</A>
<LI><A HREF="info/">More Info</A>
</UL>

</HTML>
"---~
```

The line breaks in the source code within the multiple-line text sequence will be replaced with whatever character or characters were specified in the last text configuration (first parameter).  Line breaks specified by name or number are not replaced.  Whatever type of line break characters are being used in the source code file (for example whether the source code file is a text file in Unix or DOS format) has absolutely no effect on the result or meaning of the program.

If the text within a multiple-line text sequence begins with a line break, that line break is always removed (if the text begins with multiple line breaks, only the first one is always removed).  Likewise if the text ends with a line break, that line break is always removed (only the very last one).  Line breaks specified by name or number are NOT removed.  For example:

```
~~"br,lsbra,rsbra"  ~---"
a
b
c
"---~
```

That source code is equivalent to this source code:

```
"a<br>b<br>c"
```

If a parameter in the text configuration is empty, it means no characters.  The following 3 equivalent configurations disable use of special character sequences (the ability to specify characters by name or number):

```
~~"br,,"
~~"br, , "
~~"br"
```

In the following example, all the line breaks in the text are removed except for line breaks specified by name or number:

```
~~",lsbra,rsbra"  ~---"
a
b
c
[bull]
[br]
"---~
```

That source code is equivalent to this source code:

```
"abc<bull><br>"
```

The following 4 configurations are equivalent:

```
~~"crtn br,lsbra,rsbra"
~~"#0D #0A,lsbra,rsbra"
~~"#0D #0A, lsbra, rsbra"
~~"#0D #0A, #5B, #5D"
```

A text configuration remains in effect until the end of the file.  If a text sequence using text configuration appears with no prior text configuration in the file, then the compiler produces an error message.

The text configuration is not set using a command because this processing occurs during tokenization, before commands are processed.

The concatenation feature described in a previous section can be used with configured literal text sequences beginning with tilde + quote, but NOT with multiple-line text sequences beginning with tilde + dashes + quote.  Also, normal text sequences can be concatenated with configured text sequences and vice-versa.

## Literal Character Listing

Following is a complete listing of all characters that can appear literally/directly in a normal quoted text sequence in source code stored in a plain text file.  Literally/directly meaning without specifying the character by name or number.  All other Unicode characters (including latin alphabet characters with diacritical marks) must be specified by name or number when the source code is stored in a plain text file.

<table class="MiscTable">
<tbody><tr><th>Number</th><th>Ch.</th><th>Description</th></tr>
<tr><td class="Code">0x0061</td><td>a</td><td>Small letter a.</td></tr>
<tr><td class="Code">0x0062</td><td>b</td><td>Small letter b.</td></tr>
<tr><td class="Code">0x0063</td><td>c</td><td>Small letter c.</td></tr>
<tr><td class="Code">0x0064</td><td>d</td><td>Small letter d.</td></tr>
<tr><td class="Code">0x0065</td><td>e</td><td>Small letter e.</td></tr>
<tr><td class="Code">0x0066</td><td>f</td><td>Small letter f.</td></tr>
<tr><td class="Code">0x0067</td><td>g</td><td>Small letter g.</td></tr>
<tr><td class="Code">0x0068</td><td>h</td><td>Small letter h.</td></tr>
<tr><td class="Code">0x0069</td><td>i</td><td>Small letter i.</td></tr>
<tr><td class="Code">0x006A</td><td>j</td><td>Small letter j.</td></tr>
<tr><td class="Code">0x006B</td><td>k</td><td>Small letter k.</td></tr>
<tr><td class="Code">0x006C</td><td>l</td><td>Small letter l.</td></tr>
<tr><td class="Code">0x006D</td><td>m</td><td>Small letter m.</td></tr>
<tr><td class="Code">0x006E</td><td>n</td><td>Small letter n.</td></tr>
<tr><td class="Code">0x006F</td><td>o</td><td>Small letter o.</td></tr>
<tr><td class="Code">0x0070</td><td>p</td><td>Small letter p.</td></tr>
<tr><td class="Code">0x0071</td><td>q</td><td>Small letter q.</td></tr>
<tr><td class="Code">0x0072</td><td>r</td><td>Small letter r.</td></tr>
<tr><td class="Code">0x0073</td><td>s</td><td>Small letter s.</td></tr>
<tr><td class="Code">0x0074</td><td>t</td><td>Small letter t.</td></tr>
<tr><td class="Code">0x0075</td><td>u</td><td>Small letter u.</td></tr>
<tr><td class="Code">0x0076</td><td>v</td><td>Small letter v.</td></tr>
<tr><td class="Code">0x0077</td><td>w</td><td>Small letter w.</td></tr>
<tr><td class="Code">0x0078</td><td>x</td><td>Small letter x.</td></tr>
<tr><td class="Code">0x0079</td><td>y</td><td>Small letter y.</td></tr>
<tr><td class="Code">0x007A</td><td>z</td><td>Small letter z.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">0x0041</td><td>A</td><td>Capital letter A.</td></tr>
<tr><td class="Code">0x0042</td><td>B</td><td>Capital letter B.</td></tr>
<tr><td class="Code">0x0043</td><td>C</td><td>Capital letter C.</td></tr>
<tr><td class="Code">0x0044</td><td>D</td><td>Capital letter D.</td></tr>
<tr><td class="Code">0x0045</td><td>E</td><td>Capital letter E.</td></tr>
<tr><td class="Code">0x0046</td><td>F</td><td>Capital letter F.</td></tr>
<tr><td class="Code">0x0047</td><td>G</td><td>Capital letter G.</td></tr>
<tr><td class="Code">0x0048</td><td>H</td><td>Capital letter H.</td></tr>
<tr><td class="Code">0x0049</td><td>I</td><td>Capital letter I.</td></tr>
<tr><td class="Code">0x004A</td><td>J</td><td>Capital letter J.</td></tr>
<tr><td class="Code">0x004B</td><td>K</td><td>Capital letter K.</td></tr>
<tr><td class="Code">0x004C</td><td>L</td><td>Capital letter L.</td></tr>
<tr><td class="Code">0x004D</td><td>M</td><td>Capital letter M.</td></tr>
<tr><td class="Code">0x004E</td><td>N</td><td>Capital letter N.</td></tr>
<tr><td class="Code">0x004F</td><td>O</td><td>Capital letter O.</td></tr>
<tr><td class="Code">0x0050</td><td>P</td><td>Capital letter P.</td></tr>
<tr><td class="Code">0x0051</td><td>Q</td><td>Capital letter Q.</td></tr>
<tr><td class="Code">0x0052</td><td>R</td><td>Capital letter R.</td></tr>
<tr><td class="Code">0x0053</td><td>S</td><td>Capital letter S.</td></tr>
<tr><td class="Code">0x0054</td><td>T</td><td>Capital letter T.</td></tr>
<tr><td class="Code">0x0055</td><td>U</td><td>Capital letter U.</td></tr>
<tr><td class="Code">0x0056</td><td>V</td><td>Capital letter V.</td></tr>
<tr><td class="Code">0x0057</td><td>W</td><td>Capital letter W.</td></tr>
<tr><td class="Code">0x0058</td><td>X</td><td>Capital letter X.</td></tr>
<tr><td class="Code">0x0059</td><td>Y</td><td>Capital letter Y.</td></tr>
<tr><td class="Code">0x005A</td><td>Z</td><td>Capital letter Z.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">0x0030</td><td>0</td><td>Digit zero.</td></tr>
<tr><td class="Code">0x0031</td><td>1</td><td>Digit one.</td></tr>
<tr><td class="Code">0x0032</td><td>2</td><td>Digit two.</td></tr>
<tr><td class="Code">0x0033</td><td>3</td><td>Digit three.</td></tr>
<tr><td class="Code">0x0034</td><td>4</td><td>Digit four.</td></tr>
<tr><td class="Code">0x0035</td><td>5</td><td>Digit five.</td></tr>
<tr><td class="Code">0x0036</td><td>6</td><td>Digit six.</td></tr>
<tr><td class="Code">0x0037</td><td>7</td><td>Digit seven.</td></tr>
<tr><td class="Code">0x0038</td><td>8</td><td>Digit eight.</td></tr>
<tr><td class="Code">0x0039</td><td>9</td><td>Digit nine.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">0x0020</td><td> </td><td>Normal space.</td></tr>
<tr><td class="Code">0x002E</td><td>.</td><td>Dot/period.</td></tr>
<tr><td class="Code">0x002C</td><td>,</td><td>Comma.</td></tr>
<tr><td class="Code">0x003A</td><td>:</td><td>Colon.</td></tr>
<tr><td class="Code">0x003B</td><td>;</td><td>Semicolon.</td></tr>
<tr><td class="Code">0x0021</td><td>!</td><td>Exclamation mark.</td></tr>
<tr><td class="Code">0x003F</td><td>?</td><td>Question Mark.</td></tr>
<tr><td class="Code">0x0027</td><td>'</td><td>Apostrophe.</td></tr>
<tr><td class="Code">0x0023</td><td>#</td><td>Hash.</td></tr>
<tr><td class="Code">0x0024</td><td>$</td><td>Dollar sign.</td></tr>
<tr><td class="Code">0x0025</td><td>%</td><td>Percent sign.</td></tr>
<tr><td class="Code">0x0026</td><td>&amp;</td><td>Ampersand.</td></tr>
<tr><td class="Code">0x0040</td><td>@</td><td>At mark.</td></tr>
<tr><td class="Code">0x005E</td><td>^</td><td>Circumflex/caret.</td></tr>
<tr><td class="Code">0x007E</td><td>~</td><td>Tilde.</td></tr>
<tr><td class="Code">0x002A</td><td>*</td><td>Asterisk.</td></tr>
<tr><td class="Code">0x002B</td><td>+</td><td>Plus Sign.</td></tr>
<tr><td class="Code">0x002D</td><td>-</td><td>Minus sign or dash.</td></tr>
<tr><td class="Code">0x003D</td><td>=</td><td>Equal.</td></tr>
<tr><td class="Code">0x0028</td><td>(</td><td>Open round bracket.</td></tr>
<tr><td class="Code">0x0029</td><td>)</td><td>Close round bracket.</td></tr>
<tr><td class="Code">0x005B</td><td>[</td><td>Open square bracket.</td></tr>
<tr><td class="Code">0x005D</td><td>]</td><td>Close square bracket.</td></tr>
<tr><td class="Code">0x002F</td><td>/</td><td>Forward slash.</td></tr>
<tr><td class="Code">0x005C</td><td>\</td><td>Backward slash.</td></tr>
<tr><td class="Code">0x007C</td><td>|</td><td>Vertical Line.</td></tr>
<tr><td class="Code">0x005F</td><td>_</td><td>Underscore.</td></tr>
</tbody></table>

## Character Name Listing

The following table lists all valid character names that can be used in literal/quoted text sequences in KL source code.  The "Number" column is the Unicode number of the character, in hexadecimal.  All the character names are adopted from the HTML4 standard, except for the characters marked with "Not HTML".

All the character numbers are adopted from the Unicode standard.  Unicode allows computers to consistently represent and exchange text in any of the world's writing systems and languages. Unicode defines more than 100 000 different characters, providing a standardized digital representation for each.  If you want to use a character not included in the following table, then you must specify it by number because there is no name in KL for it.

<table class="MiscTable">
<tbody><tr><th>Name</th><th>Number</th><th>Description</th></tr>
<tr><td class="Code">br</td><td class="Code">0x000A</td><td>Line break.  (Not exactly HTML.)</td></tr>
<tr><td class="Code">crtn</td><td class="Code">0x000D</td><td>Carriage return.  (Not HTML.)</td></tr>
<tr><td class="Code">tab</td><td class="Code">0x0009</td><td>Horizontal tab.  (Not HTML.)</td></tr>
<tr><td class="Code">sp</td><td class="Code">0x0020</td><td>Normal space. (Not HTML.)</td></tr>
<tr><td class="Code">nbsp</td><td class="Code">0x00A0</td><td>Non-breaking space.</td></tr>
<tr><td class="Code">ensp</td><td class="Code">0x2002</td><td>En space.</td></tr>
<tr><td class="Code">emsp</td><td class="Code">0x2003</td><td>Em space.</td></tr>
<tr><td class="Code">thinsp</td><td class="Code">0x2009</td><td>Thin space.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">lcbra</td><td class="Code">0x007B</td><td>Left curly bracket/brace.  (Not HTML.  See also laquo, etc.)</td></tr>
<tr><td class="Code">rcbra</td><td class="Code">0x007D</td><td>Right curly bracket/brace.  (Not HTML.)</td></tr>
<tr><td class="Code">lsbra</td><td class="Code">0x005B</td><td>Left square bracket/brace.  (Not HTML.)</td></tr>
<tr><td class="Code">rsbra</td><td class="Code">0x005D</td><td>Right square bracket/brace.  (Not HTML.)</td></tr>
<tr><td class="Code">lrbra</td><td class="Code">0x0028</td><td>Left round bracket/brace / parenthesis.  (Not HTML.)</td></tr>
<tr><td class="Code">rrbra</td><td class="Code">0x0029</td><td>Right round bracket/brace / parenthesis.  (Not HTML.)</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">amp</td><td class="Code">0x0026</td><td>Ampersand symbol.</td></tr>
<tr><td class="Code">ndash</td><td class="Code">0x2013</td><td>En dash.</td></tr>
<tr><td class="Code">mdash</td><td class="Code">0x2014</td><td>Em dash.</td></tr>
<tr><td class="Code">shy</td><td class="Code">0x00AD</td><td>Soft hyphen.</td></tr>
<tr><td class="Code">bull</td><td class="Code">0x2022</td><td>Bullet (solid small circle).</td></tr>
<tr><td class="Code">loz</td><td class="Code">0x25CA</td><td>Lozenge.</td></tr>
<tr><td class="Code">dagger</td><td class="Code">0x2020</td><td>Dagger.</td></tr>
<tr><td class="Code">Dagger</td><td class="Code">0x2021</td><td>Double dagger.</td></tr>
<tr><td class="Code">permil</td><td class="Code">0x2030</td><td>Per-mille sign.</td></tr>
<tr><td class="Code">deg</td><td class="Code">0x00B0</td><td>Degree sign.</td></tr>
<tr><td class="Code">micro</td><td class="Code">0x00B5</td><td>Micro sign.</td></tr>
<tr><td class="Code">para</td><td class="Code">0x00B6</td><td>Paragraph sign.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">spades</td><td class="Code">0x2660</td><td>Solid spade suit (cards).</td></tr>
<tr><td class="Code">clubs</td><td class="Code">0x2663</td><td>Solid club suit (cards).</td></tr>
<tr><td class="Code">hearts</td><td class="Code">0x2665</td><td>Solid heart suit (cards).</td></tr>
<tr><td class="Code">diams</td><td class="Code">0x2666</td><td>Solid diamond suit (cards).</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">cent</td><td class="Code">0x00A2</td><td>Cent sign.</td></tr>
<tr><td class="Code">pound</td><td class="Code">0x00A3</td><td>Pound sign.</td></tr>
<tr><td class="Code">curren</td><td class="Code">0x00A4</td><td>Currency sign.</td></tr>
<tr><td class="Code">yen</td><td class="Code">0x00A5</td><td>Yen sign.</td></tr>
<tr><td class="Code">euro</td><td class="Code">0x20AC</td><td>Euro sign.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">iexcl</td><td class="Code">0x00A1</td><td>Inverted exclamation mark.</td></tr>
<tr><td class="Code">iquest</td><td class="Code">0x00BF</td><td>Inverted question mark.</td></tr>
<tr><td class="Code">middot</td><td class="Code">0x00B7</td><td>Middle dot.</td></tr>
<tr><td class="Code">brvbar</td><td class="Code">0x00A6</td><td>Broken vertical bar.</td></tr>
<tr><td class="Code">sect</td><td class="Code">0x00A7</td><td>Section sign.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">uml</td><td class="Code">0x00A8</td><td>Umlaut/diaeresis.</td></tr>
<tr><td class="Code">acute</td><td class="Code">0x00B4</td><td>Acute accent.</td></tr>
<tr><td class="Code">cedil</td><td class="Code">0x00B8</td><td>Spacing cedilla.</td></tr>
<tr><td class="Code">macr</td><td class="Code">0x00AF</td><td>Spacing macron.</td></tr>
<tr><td class="Code">circ</td><td class="Code">0x02C6</td><td>Modifier letter circumflex accent.</td></tr>
<tr><td class="Code">tilde</td><td class="Code">0x02DC</td><td>Small tilde.</td></tr>
<tr><td class="Code">ordf</td><td class="Code">0x00AA</td><td>Feminine ordinal indicator.</td></tr>
<tr><td class="Code">ordm</td><td class="Code">0x00BA</td><td>Masculine ordinal indicator.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">copy</td><td class="Code">0x00A9</td><td>Copyright sign.</td></tr>
<tr><td class="Code">trade</td><td class="Code">0x2122</td><td>Trademark sign.</td></tr>
<tr><td class="Code">reg</td><td class="Code">0x00AE</td><td>Registered trade mark sign.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">apos</td><td class="Code">0x0027</td><td>Apostrophe.</td></tr>
<tr><td class="Code">quot</td><td class="Code">0x0022</td><td>Double quotation mark.</td></tr>
<tr><td class="Code">laquo</td><td class="Code">0x00AB</td><td>Left-pointing double angle quotation mark.</td></tr>
<tr><td class="Code">raquo</td><td class="Code">0x00BB</td><td>Right-pointing double angle quotation mark.</td></tr>
<tr><td class="Code">lsquo</td><td class="Code">0x2018</td><td>Left single quotation mark.</td></tr>
<tr><td class="Code">rsquo</td><td class="Code">0x2019</td><td>Right single quotation mark.</td></tr>
<tr><td class="Code">sbquo</td><td class="Code">0x201A</td><td>Single low-9 quotation mark.</td></tr>
<tr><td class="Code">bdquo</td><td class="Code">0x201E</td><td>Double low-9 quotation mark.</td></tr>
<tr><td class="Code">ldquo</td><td class="Code">0x201C</td><td>Left double quotation mark.</td></tr>
<tr><td class="Code">rdquo</td><td class="Code">0x201D</td><td>Right double quotation mark.</td></tr>
<tr><td class="Code">lsaquo</td><td class="Code">0x2039</td><td>Single left-pointing angle quotation mark.</td></tr>
<tr><td class="Code">rsaquo</td><td class="Code">0x203A</td><td>Single right-pointing angle quotation mark.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">Agrave</td><td class="Code">0x00C0</td><td>Latin capital letter A with grave.</td></tr>
<tr><td class="Code">Aacute</td><td class="Code">0x00C1</td><td>Latin capital letter A with acute.</td></tr>
<tr><td class="Code">Acirc</td><td class="Code">0x00C2</td><td>Latin capital letter A with circumflex.</td></tr>
<tr><td class="Code">Atilde</td><td class="Code">0x00C3</td><td>Latin capital letter A with tilde.</td></tr>
<tr><td class="Code">Auml</td><td class="Code">0x00C4</td><td>Latin capital letter A with umlaut/diaeresis.</td></tr>
<tr><td class="Code">Aring</td><td class="Code">0x00C5</td><td>Latin capital letter A with ring above.</td></tr>
<tr><td class="Code">AElig</td><td class="Code">0x00C6</td><td>Latin capital ligature AE.</td></tr>
<tr><td class="Code">Ccedil</td><td class="Code">0x00C7</td><td>Latin capital letter C with cedilla.</td></tr>
<tr><td class="Code">Egrave</td><td class="Code">0x00C8</td><td>Latin capital letter E with grave.</td></tr>
<tr><td class="Code">Eacute</td><td class="Code">0x00C9</td><td>Latin capital letter E with acute.</td></tr>
<tr><td class="Code">Ecirc</td><td class="Code">0x00CA</td><td>Latin capital letter E with circumflex.</td></tr>
<tr><td class="Code">Euml</td><td class="Code">0x00CB</td><td>Latin capital letter E with diaeresis.</td></tr>
<tr><td class="Code">Igrave</td><td class="Code">0x00CC</td><td>Latin capital letter I with grave.</td></tr>
<tr><td class="Code">Iacute</td><td class="Code">0x00CD</td><td>Latin capital letter I with acute.</td></tr>
<tr><td class="Code">Icirc</td><td class="Code">0x00CE</td><td>Latin capital letter I with circumflex.</td></tr>
<tr><td class="Code">Iuml</td><td class="Code">0x00CF</td><td>Latin capital letter I with umlaut/diaeresis.</td></tr>
<tr><td class="Code">ETH</td><td class="Code">0x00D0</td><td>Latin capital letter ETH.</td></tr>
<tr><td class="Code">Ntilde</td><td class="Code">0x00D1</td><td>Latin capital letter N with tilde.</td></tr>
<tr><td class="Code">OElig</td><td class="Code">0x0152</td><td>Latin capital ligature OE.</td></tr>
<tr><td class="Code">Ograve</td><td class="Code">0x00D2</td><td>Latin capital letter O with grave.</td></tr>
<tr><td class="Code">Oacute</td><td class="Code">0x00D3</td><td>Latin capital letter O with acute.</td></tr>
<tr><td class="Code">Ocirc</td><td class="Code">0x00D4</td><td>Latin capital letter O with circumflex.</td></tr>
<tr><td class="Code">Otilde</td><td class="Code">0x00D5</td><td>Latin capital letter O with tilde.</td></tr>
<tr><td class="Code">Ouml</td><td class="Code">0x00D6</td><td>Latin capital letter O with diaeresis.</td></tr>
<tr><td class="Code">Oslash</td><td class="Code">0x00D8</td><td>Latin capital letter O with stroke.</td></tr>
<tr><td class="Code">Scaron</td><td class="Code">0x0160</td><td>Latin capital letter S with caron.</td></tr>
<tr><td class="Code">Ugrave</td><td class="Code">0x00D9</td><td>Latin capital letter U with grave.</td></tr>
<tr><td class="Code">Uacute</td><td class="Code">0x00DA</td><td>Latin capital letter U with acute.</td></tr>
<tr><td class="Code">Ucirc</td><td class="Code">0x00DB</td><td>Latin capital letter U with circumflex.</td></tr>
<tr><td class="Code">Uuml</td><td class="Code">0x00DC</td><td>Latin capital letter U with diaeresis.</td></tr>
<tr><td class="Code">Yacute</td><td class="Code">0x00DD</td><td>Latin capital letter Y with acute.</td></tr>
<tr><td class="Code">Yuml</td><td class="Code">0x0178</td><td>Latin capital letter Y with diaeresis.</td></tr>
<tr><td class="Code">THORN</td><td class="Code">0x00DE</td><td>Latin capital letter THORN.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">szlig</td><td class="Code">0x00DF</td><td>Latin small letter sharp s.</td></tr>
<tr><td class="Code">agrave</td><td class="Code">0x00E0</td><td>Latin small letter a with grave.</td></tr>
<tr><td class="Code">aacute</td><td class="Code">0x00E1</td><td>Latin small letter a with acute.</td></tr>
<tr><td class="Code">acirc</td><td class="Code">0x00E2</td><td>Latin small letter a with circumflex.</td></tr>
<tr><td class="Code">atilde</td><td class="Code">0x00E3</td><td>Latin small letter a with tilde.</td></tr>
<tr><td class="Code">auml</td><td class="Code">0x00E4</td><td>Latin small letter a with diaeresis.</td></tr>
<tr><td class="Code">aring</td><td class="Code">0x00E5</td><td>Latin small letter a with ring above.</td></tr>
<tr><td class="Code">aelig</td><td class="Code">0x00E6</td><td>Latin small ligature ae.</td></tr>
<tr><td class="Code">ccedil</td><td class="Code">0x00E7</td><td>Latin small letter c with cedilla.</td></tr>
<tr><td class="Code">egrave</td><td class="Code">0x00E8</td><td>Latin small letter e with grave.</td></tr>
<tr><td class="Code">eacute</td><td class="Code">0x00E9</td><td>Latin small letter e with acute.</td></tr>
<tr><td class="Code">ecirc</td><td class="Code">0x00EA</td><td>Latin small letter e with circumflex.</td></tr>
<tr><td class="Code">euml</td><td class="Code">0x00EB</td><td>Latin small letter e with diaeresis.</td></tr>
<tr><td class="Code">igrave</td><td class="Code">0x00EC</td><td>Latin small letter i with grave.</td></tr>
<tr><td class="Code">iacute</td><td class="Code">0x00ED</td><td>Latin small letter i with acute.</td></tr>
<tr><td class="Code">icirc</td><td class="Code">0x00EE</td><td>Latin small letter i with circumflex.</td></tr>
<tr><td class="Code">iuml</td><td class="Code">0x00EF</td><td>Latin small letter i with diaeresis.</td></tr>
<tr><td class="Code">eth</td><td class="Code">0x00F0</td><td>Latin small letter eth.</td></tr>
<tr><td class="Code">ntilde</td><td class="Code">0x00F1</td><td>Latin small letter n with tilde.</td></tr>
<tr><td class="Code">oelig</td><td class="Code">0x0153</td><td>Latin small ligature oe.</td></tr>
<tr><td class="Code">ograve</td><td class="Code">0x00F2</td><td>Latin small letter o with grave.</td></tr>
<tr><td class="Code">oacute</td><td class="Code">0x00F3</td><td>Latin small letter o with acute.</td></tr>
<tr><td class="Code">ocirc</td><td class="Code">0x00F4</td><td>Latin small letter o with circumflex.</td></tr>
<tr><td class="Code">otilde</td><td class="Code">0x00F5</td><td>Latin small letter o with tilde.</td></tr>
<tr><td class="Code">ouml</td><td class="Code">0x00F6</td><td>Latin small letter o with diaeresis.</td></tr>
<tr><td class="Code">oslash</td><td class="Code">0x00F8</td><td>Latin small letter o with stroke.</td></tr>
<tr><td class="Code">scaron</td><td class="Code">0x0161</td><td>Latin small letter s with caron.</td></tr>
<tr><td class="Code">ugrave</td><td class="Code">0x00F9</td><td>Latin small letter u with grave.</td></tr>
<tr><td class="Code">uacute</td><td class="Code">0x00FA</td><td>Latin small letter u with acute.</td></tr>
<tr><td class="Code">ucirc</td><td class="Code">0x00FB</td><td>Latin small letter u with circumflex.</td></tr>
<tr><td class="Code">uuml</td><td class="Code">0x00FC</td><td>Latin small letter u with diaeresis.</td></tr>
<tr><td class="Code">yacute</td><td class="Code">0x00FD</td><td>Latin small letter y with acute.</td></tr>
<tr><td class="Code">yuml</td><td class="Code">0x00FF</td><td>Latin small letter y with diaeresis.</td></tr>
<tr><td class="Code">thorn</td><td class="Code">0x00FE</td><td>Latin small letter thorn.</td></tr>
<tr><td class="Code">fnof</td><td class="Code">0x0192</td><td>Latin small f with hook = function.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">Alpha</td><td class="Code">0x0391</td><td>Greek capital letter alpha.</td></tr>
<tr><td class="Code">Beta</td><td class="Code">0x0392</td><td>Greek capital letter beta.</td></tr>
<tr><td class="Code">Gamma</td><td class="Code">0x0393</td><td>Greek capital letter gamma.</td></tr>
<tr><td class="Code">Delta</td><td class="Code">0x0394</td><td>Greek capital letter delta.</td></tr>
<tr><td class="Code">Epsilon</td><td class="Code">0x0395</td><td>Greek capital letter epsilon.</td></tr>
<tr><td class="Code">Zeta</td><td class="Code">0x0396</td><td>Greek capital letter zeta.</td></tr>
<tr><td class="Code">Eta</td><td class="Code">0x0397</td><td>Greek capital letter eta.</td></tr>
<tr><td class="Code">Theta</td><td class="Code">0x0398</td><td>Greek capital letter theta.</td></tr>
<tr><td class="Code">Iota</td><td class="Code">0x0399</td><td>Greek capital letter iota.</td></tr>
<tr><td class="Code">Kappa</td><td class="Code">0x039A</td><td>Greek capital letter kappa.</td></tr>
<tr><td class="Code">Lambda</td><td class="Code">0x039B</td><td>Greek capital letter lambda.</td></tr>
<tr><td class="Code">Mu</td><td class="Code">0x039C</td><td>Greek capital letter mu.</td></tr>
<tr><td class="Code">Nu</td><td class="Code">0x039D</td><td>Greek capital letter nu.</td></tr>
<tr><td class="Code">Xi</td><td class="Code">0x039E</td><td>Greek capital letter xi.</td></tr>
<tr><td class="Code">Omicron</td><td class="Code">0x039F</td><td>Greek capital letter omicron.</td></tr>
<tr><td class="Code">Pi</td><td class="Code">0x03A0</td><td>Greek capital letter pi.</td></tr>
<tr><td class="Code">Rho</td><td class="Code">0x03A1</td><td>Greek capital letter rho.</td></tr>
<tr><td class="Code">Sigma</td><td class="Code">0x03A3</td><td>Greek capital letter sigma.</td></tr>
<tr><td class="Code">Tau</td><td class="Code">0x03A4</td><td>Greek capital letter tau.</td></tr>
<tr><td class="Code">Upsilon</td><td class="Code">0x03A5</td><td>Greek capital letter upsilon.</td></tr>
<tr><td class="Code">Phi</td><td class="Code">0x03A6</td><td>Greek capital letter phi.</td></tr>
<tr><td class="Code">Chi</td><td class="Code">0x03A7</td><td>Greek capital letter chi.</td></tr>
<tr><td class="Code">Psi</td><td class="Code">0x03A8</td><td>Greek capital letter psi.</td></tr>
<tr><td class="Code">Omega</td><td class="Code">0x03A9</td><td>Greek capital letter omega.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">alpha</td><td class="Code">0x03B1</td><td>Greek small letter alpha.</td></tr>
<tr><td class="Code">beta</td><td class="Code">0x03B2</td><td>Greek small letter beta.</td></tr>
<tr><td class="Code">gamma</td><td class="Code">0x03B3</td><td>Greek small letter gamma.</td></tr>
<tr><td class="Code">delta</td><td class="Code">0x03B4</td><td>Greek small letter delta.</td></tr>
<tr><td class="Code">epsilon</td><td class="Code">0x03B5</td><td>Greek small letter epsilon.</td></tr>
<tr><td class="Code">zeta</td><td class="Code">0x03B6</td><td>Greek small letter zeta.</td></tr>
<tr><td class="Code">eta</td><td class="Code">0x03B7</td><td>Greek small letter eta.</td></tr>
<tr><td class="Code">theta</td><td class="Code">0x03B8</td><td>Greek small letter theta.</td></tr>
<tr><td class="Code">iota</td><td class="Code">0x03B9</td><td>Greek small letter iota.</td></tr>
<tr><td class="Code">kappa</td><td class="Code">0x03BA</td><td>Greek small letter kappa.</td></tr>
<tr><td class="Code">lambda</td><td class="Code">0x03BB</td><td>Greek small letter lambda.</td></tr>
<tr><td class="Code">mu</td><td class="Code">0x03BC</td><td>Greek small letter mu.</td></tr>
<tr><td class="Code">nu</td><td class="Code">0x03BD</td><td>Greek small letter nu.</td></tr>
<tr><td class="Code">xi</td><td class="Code">0x03BE</td><td>Greek small letter xi.</td></tr>
<tr><td class="Code">omicron</td><td class="Code">0x03BF</td><td>Greek small letter omicron.</td></tr>
<tr><td class="Code">pi</td><td class="Code">0x03C0</td><td>Greek small letter pi.</td></tr>
<tr><td class="Code">rho</td><td class="Code">0x03C1</td><td>Greek small letter rho.</td></tr>
<tr><td class="Code">sigmaf</td><td class="Code">0x03C2</td><td>Greek small letter final sigma.</td></tr>
<tr><td class="Code">sigma</td><td class="Code">0x03C3</td><td>Greek small letter sigma.</td></tr>
<tr><td class="Code">tau</td><td class="Code">0x03C4</td><td>Greek small letter tau.</td></tr>
<tr><td class="Code">upsilon</td><td class="Code">0x03C5</td><td>Greek small letter upsilon.</td></tr>
<tr><td class="Code">phi</td><td class="Code">0x03C6</td><td>Greek small letter phi.</td></tr>
<tr><td class="Code">chi</td><td class="Code">0x03C7</td><td>Greek small letter chi.</td></tr>
<tr><td class="Code">psi</td><td class="Code">0x03C8</td><td>Greek small letter psi.</td></tr>
<tr><td class="Code">omega</td><td class="Code">0x03C9</td><td>Greek small letter omega.</td></tr>
<tr><td class="Code">thetasym</td><td class="Code">0x03D1</td><td>Greek small letter theta symbol.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">upsih</td><td class="Code">0x03D2</td><td>Greek upsilon with hook symbol.</td></tr>
<tr><td class="Code">piv</td><td class="Code">0x03D6</td><td>Greek pi symbol.</td></tr>
<tr><td class="Code">hellip</td><td class="Code">0x2026</td><td>Horizontal ellipsis = three dot leader.</td></tr>
<tr><td class="Code">prime</td><td class="Code">0x2032</td><td>Prime = minutes = feet.</td></tr>
<tr><td class="Code">Prime</td><td class="Code">0x2033</td><td>Double prime = seconds = inches.</td></tr>
<tr><td class="Code">oline</td><td class="Code">0x203E</td><td>Overline = spacing overscore.</td></tr>
<tr><td class="Code">weierp</td><td class="Code">0x2118</td><td>Script capital P = power set.</td></tr>
<tr><td class="Code">image</td><td class="Code">0x2111</td><td>Blackletter capital I = imaginary part.</td></tr>
<tr><td class="Code">real</td><td class="Code">0x211C</td><td>Blackletter capital R = real part symbol.</td></tr>
<tr><td class="Code">alefsym</td><td class="Code">0x2135</td><td>Alef symbol = first transfinite cardinal.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">larr</td><td class="Code">0x2190</td><td>Leftwards arrow.</td></tr>
<tr><td class="Code">uarr</td><td class="Code">0x2191</td><td>Upwards arrow.</td></tr>
<tr><td class="Code">rarr</td><td class="Code">0x2192</td><td>Rightwards arrow.</td></tr>
<tr><td class="Code">darr</td><td class="Code">0x2193</td><td>Downwards arrow.</td></tr>
<tr><td class="Code">harr</td><td class="Code">0x2194</td><td>Left right arrow.</td></tr>
<tr><td class="Code">crarr</td><td class="Code">0x21B5</td><td>Downwards arrow with corner leftwards.</td></tr>
<tr><td class="Code">lArr</td><td class="Code">0x21D0</td><td>Leftwards double arrow.</td></tr>
<tr><td class="Code">uArr</td><td class="Code">0x21D1</td><td>Upwards double arrow.</td></tr>
<tr><td class="Code">rArr</td><td class="Code">0x21D2</td><td>Rightwards double arrow.</td></tr>
<tr><td class="Code">dArr</td><td class="Code">0x21D3</td><td>Downwards double arrow.</td></tr>
<tr><td class="Code">hArr</td><td class="Code">0x21D4</td><td>Left right double arrow.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">lt</td><td class="Code">0x003C</td><td>Less-than symbol.</td></tr>
<tr><td class="Code">gt</td><td class="Code">0x003E</td><td>Greater-than symbol.</td></tr>
<tr><td class="Code">le</td><td class="Code">0x2264</td><td>Less-than-or-equal-to symbol.</td></tr>
<tr><td class="Code">ge</td><td class="Code">0x2265</td><td>Greater-than-or-equal-to symbol.</td></tr>
<tr><td class="Code">ne</td><td class="Code">0x2260</td><td>Not-equal-to symbol.</td></tr>
<tr><td class="Code">times</td><td class="Code">0x00D7</td><td>Multiplication sign.</td></tr>
<tr><td class="Code">divide</td><td class="Code">0x00F7</td><td>Division sign.</td></tr>
<tr><td class="Code">plusmn</td><td class="Code">0x00B1</td><td>Plus-or-minus sign.</td></tr>
<tr><td class="Code">not</td><td class="Code">0x00AC</td><td>Not sign.</td></tr>
<tr><td class="Code">sup1</td><td class="Code">0x00B9</td><td>Superscript digit one.</td></tr>
<tr><td class="Code">sup2</td><td class="Code">0x00B2</td><td>Superscript digit two.</td></tr>
<tr><td class="Code">sup3</td><td class="Code">0x00B3</td><td>Superscript digit three.</td></tr>
<tr><td class="Code">forall</td><td class="Code">0x2200</td><td>For all.</td></tr>
<tr><td class="Code">part</td><td class="Code">0x2202</td><td>Partial differential.</td></tr>
<tr><td class="Code">exist</td><td class="Code">0x2203</td><td>There exists.</td></tr>
<tr><td class="Code">empty</td><td class="Code">0x2205</td><td>Empty set = null set = diameter.</td></tr>
<tr><td class="Code">nabla</td><td class="Code">0x2207</td><td>Nabla = backward difference.</td></tr>
<tr><td class="Code">isin</td><td class="Code">0x2208</td><td>Element of.</td></tr>
<tr><td class="Code">notin</td><td class="Code">0x2209</td><td>Not an element of.</td></tr>
<tr><td class="Code">ni</td><td class="Code">0x220B</td><td>Contains as member.</td></tr>
<tr><td class="Code">prod</td><td class="Code">0x220F</td><td>N-ary product = product sign.</td></tr>
<tr><td class="Code">sum</td><td class="Code">0x2211</td><td>N-ary sumation.</td></tr>
<tr><td class="Code">minus</td><td class="Code">0x2212</td><td>Minus sign.</td></tr>
<tr><td class="Code">lowast</td><td class="Code">0x2217</td><td>Asterisk operator.</td></tr>
<tr><td class="Code">radic</td><td class="Code">0x221A</td><td>Square root = radical sign.</td></tr>
<tr><td class="Code">prop</td><td class="Code">0x221D</td><td>Proportional to.</td></tr>
<tr><td class="Code">infin</td><td class="Code">0x221E</td><td>Infinity.</td></tr>
<tr><td class="Code">ang</td><td class="Code">0x2220</td><td>Angle.</td></tr>
<tr><td class="Code">and</td><td class="Code">0x2227</td><td>Logical and = wedge.</td></tr>
<tr><td class="Code">or</td><td class="Code">0x2228</td><td>Logical or = vee.</td></tr>
<tr><td class="Code">cap</td><td class="Code">0x2229</td><td>Intersection = cap.</td></tr>
<tr><td class="Code">cup</td><td class="Code">0x222A</td><td>Union = cup.</td></tr>
<tr><td class="Code">int</td><td class="Code">0x222B</td><td>Integral.</td></tr>
<tr><td class="Code">there4</td><td class="Code">0x2234</td><td>Therefore.</td></tr>
<tr><td class="Code">sim</td><td class="Code">0x223C</td><td>Tilde operator = varies with = similar to.</td></tr>
<tr><td class="Code">cong</td><td class="Code">0x2245</td><td>Approximately equal to.</td></tr>
<tr><td class="Code">asymp</td><td class="Code">0x2248</td><td>Almost equal to = asymptotic to.</td></tr>
<tr><td class="Code">equiv</td><td class="Code">0x2261</td><td>Identical to.</td></tr>
<tr><td class="Code">sub</td><td class="Code">0x2282</td><td>Subset of.</td></tr>
<tr><td class="Code">sup</td><td class="Code">0x2283</td><td>Superset of.</td></tr>
<tr><td class="Code">nsub</td><td class="Code">0x2284</td><td>Not a subset of.</td></tr>
<tr><td class="Code">sube</td><td class="Code">0x2286</td><td>Subset of or equal to.</td></tr>
<tr><td class="Code">supe</td><td class="Code">0x2287</td><td>Superset of or equal to.</td></tr>
<tr><td class="Code">oplus</td><td class="Code">0x2295</td><td>Circled plus = direct sum.</td></tr>
<tr><td class="Code">otimes</td><td class="Code">0x2297</td><td>Circled times = vector product.</td></tr>
<tr><td class="Code">perp</td><td class="Code">0x22A5</td><td>Up tack = orthogonal to = perpendicular.</td></tr>
<tr><td class="Code">sdot</td><td class="Code">0x22C5</td><td>Dot operator.</td></tr>
<tr><td class="Code">lceil</td><td class="Code">0x2308</td><td>Left ceiling = apl upstile.</td></tr>
<tr><td class="Code">rceil</td><td class="Code">0x2309</td><td>Right ceiling.</td></tr>
<tr><td class="Code">lfloor</td><td class="Code">0x230A</td><td>Left floor = apl downstile.</td></tr>
<tr><td class="Code">rfloor</td><td class="Code">0x230B</td><td>Right floor.</td></tr>
<tr><td class="Code">lang</td><td class="Code">0x2329</td><td>Left-pointing angle bracket = bra.</td></tr>
<tr><td class="Code">rang</td><td class="Code">0x232A</td><td>Right-pointing angle bracket = ket.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">frac14</td><td class="Code">0x00BC</td><td>Fraction one quarter.</td></tr>
<tr><td class="Code">frac12</td><td class="Code">0x00BD</td><td>Fraction one half.</td></tr>
<tr><td class="Code">frac34</td><td class="Code">0x00BE</td><td>Fraction three quarters.</td></tr>
<tr><td class="Code">frasl</td><td class="Code">0x2044</td><td>Fraction slash.</td></tr>
<tr><td class="Separator" colspan="3"> </td></tr>
<tr><td class="Code">zwnj</td><td class="Code">0x200C</td><td>Zero width non-joiner.</td></tr>
<tr><td class="Code">zwj</td><td class="Code">0x200D</td><td>Zero width joiner.</td></tr>
<tr><td class="Code">lrm</td><td class="Code">0x200E</td><td>Left-to-right mark.</td></tr>
<tr><td class="Code">rlm</td><td class="Code">0x200F</td><td>Right-to-left mark.</td></tr>
<tr><td class="Code">orepl</td><td class="Code">0xFFFC</td><td>Object Replacement Character. (Not HTML.)</td></tr>
<tr><td class="Code">repl</td><td class="Code">0xFFFD</td><td>Replacement Character. (Not HTML.)</td></tr>
</tbody></table>

[\[Documentation main page\]](Haxial Compiler Documentation.md)
