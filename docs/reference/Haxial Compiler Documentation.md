---
source_file: Haxial Compiler Documentation.html
original_url: http://www.haxial.com/products/compiler/docs/
wayback_capture_url: https://web.archive.org/web/20081121002135/http://www.haxial.com/products/compiler/docs/
wayback_capture_timestamp: 20081121002135
note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/.
---

*The Haxial Programming Language*

# Documentation

- [Design Philosophy and Advantages](http://www.haxial.com/products/compiler/docs/philos-and-adv.html)
- [General Syntax](http://www.haxial.com/products/compiler/docs/gensyntax.html)
- [Literal Numbers](http://www.haxial.com/products/compiler/docs/literal-numbers.html)
- [Variables](http://www.haxial.com/products/compiler/docs/variables.html)
- [Command Implementations](http://www.haxial.com/products/compiler/docs/cmd-impls.html)
- [Function Implementations](http://www.haxial.com/products/compiler/docs/func-impls.html)
- [Flow Control](http://www.haxial.com/products/compiler/docs/flow-control.html)
- [Expressions](http://www.haxial.com/products/compiler/docs/expressions.html)
- [Variable/Attribute Types](http://www.haxial.com/products/compiler/docs/attrib-types.html)
- [Literal/Quoted Text](http://www.haxial.com/products/compiler/docs/literal-text.html)
- [Records and Tuples](http://www.haxial.com/products/compiler/docs/records-tuples.html)
- [Operator Precedence](http://www.haxial.com/products/compiler/docs/oper-prec.html)
- [References](http://www.haxial.com/products/compiler/docs/references.html)
- [Reference Subsets](http://www.haxial.com/products/compiler/docs/refsubsets.html)
- [Command and Function References](http://www.haxial.com/products/compiler/docs/cmd-refs.html)
- [Arithmetic Overflow](http://www.haxial.com/products/compiler/docs/arith-overflow.html)
- [Error Management](http://www.haxial.com/products/compiler/docs/errors.html)
- [Configurations](http://www.haxial.com/products/compiler/docs/configurations.html)
- [Translate](http://www.haxial.com/products/compiler/docs/translate.html)
- [Pointers](http://www.haxial.com/products/compiler/docs/pointers.html)
- [Measurement Units](http://www.haxial.com/products/compiler/docs/measurement-units.html)
- [Criticisms of Other Languages](http://www.haxial.com/products/compiler/docs/other-langs.html)

Module documentation:

- [View Standard Library Reference](Table of Content.md)
- [MText](MText.md) -- Text objects.
- [MArray](MArray.md) -- An array/list of values.
- [MURL](MURL.md) -- Create and read Uniform Resource Locator (URL) objects.  Used for identifying locations/resources in networking and file systems.

Module documentation to be added:

- [MGUI](http://www.haxial.com/products/compiler/docs/MGUI.html) -- Creating/displaying a Graphical User Interface (GUI) for the user, and managing it.  Can use local or remote GUI server.  (There is no other way of displaying graphics or images to the user.)
- [MCLI](http://www.haxial.com/products/compiler/docs/MCLI.html) -- Communicating with the user via a text-based Command Line Interface (CLI).
- [MSocket](http://www.haxial.com/products/compiler/docs/MSocket.html) -- Data transfer, networking, messaging, TCP/IP, ethernet, etc.  Also used to retrieve and modify file data.  Uses URLs.
- [MIndexedArray](http://www.haxial.com/products/compiler/docs/MIndexedArray.html) -- Array of items with attributes indexed for fast searching. Advanced associative array.
- [MChain](http://www.haxial.com/products/compiler/docs/MChain.html) -- Link records together to form a traversable chain either flat or hierarchical (list or tree).  Link types (next/prev/parent/etc) are individually enabled.
- [MMessage](http://www.haxial.com/products/compiler/docs/MMessage.html) -- Inter-process messaging system supporting both local and remote processes.
- [MFileSys](http://www.haxial.com/products/compiler/docs/MFileSys.html) -- File System, files, folders, volumes, disks, etc.
- [MDatabase](http://www.haxial.com/products/compiler/docs/MDatabase.html) -- Access to database engines, including SQL databases. sqlite. ODBC.
- [MExtFlatten](http://www.haxial.com/products/compiler/docs/MExtFlatten.html) -- Extensible Flattening Format (XFF).
- [MEncrypt](http://www.haxial.com/products/compiler/docs/MEncrypt.html) -- Interface to various encryption algorithms.  AES.
- [MMsgDigest](http://www.haxial.com/products/compiler/docs/MMsgDigest.html) -- Interface to various message digest / hashing / checksum algorithms.  SHA. CRC. FNV.
- [MTime](http://www.haxial.com/products/compiler/docs/MTime.html) -- Getting the current time/date, calculating elapsed time, etc.
- [MFracFloat](http://www.haxial.com/products/compiler/docs/MFracFloat.html) -- Practically unlimited precision fractional floating-point numbers in any radix/base.  Useful for advanced maths and asymmetric cryptography.
- [MJournalFile](http://www.haxial.com/products/compiler/docs/MJournalFile.html) -- Efficiently storing messages to a journal/log file.
- [MBinDataReader](http://www.haxial.com/products/compiler/docs/MBinDataReader.html) -- Read a file (or data stream) in a binary data format.  Both big and little endian supported.
- [MBinDataMaker](http://www.haxial.com/products/compiler/docs/MBinDataMaker.html) -- Make a file in a binary data format.  Both big and little endian supported.

Third-party libraries to be supported:

- [MZlib](http://www.haxial.com/products/compiler/docs/MZlib.html) -- zlib compression library.
- [MPNG](http://www.haxial.com/products/compiler/docs/MPNG.html) -- Interface to LibPNG library for making and decoding PNG images.
- [MJPEG](http://www.haxial.com/products/compiler/docs/MJPEG.html) -- Interface to IJG library for making and decoding JPEG images. Or perhaps as a generic MImageDecoder module with plugins, or perhaps a part of MGUI.
- [MImageMagick](http://www.haxial.com/products/compiler/docs/MImageMagick.html) -- Interface to ImageMagick image manipulation and conversion library.
- [MRegex](http://www.haxial.com/products/compiler/docs/MRegex.html) -- Searching using Regular Expressions. PCRE or Oniguruma library.
