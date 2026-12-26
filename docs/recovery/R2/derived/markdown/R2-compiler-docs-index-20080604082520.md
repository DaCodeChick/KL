---
source_file: R2-compiler-docs-index-20080604082520.html
original_url: http://www.haxial.com:80/products/compiler/docs/
wayback_capture_url: https://web.archive.org/web/20080604082520/http://www.haxial.com:80/products/compiler/docs/
wayback_capture_timestamp: 20080604082520
note: Mechanically converted mirror. Authoritative source is the original HTML in docs/recovery/R2/raw/html/ (R2 candidate; not the KL-old corpus).
---

*The Haxial Programming Language*

# Documentation

- [Design Philosophy and Advantages](philos-and-adv.html)
 [General Syntax](gensyntax.html)
 [Literal Numbers](literal-numbers.html)
 [Variables](variables.html)
 [Command Implementations](cmd-impls.html)
 [Flow Control](flow-control.html)
 [Expressions](expressions.html)
 [Variable/Attribute Types](attrib-types.html)
 [Literal/Quoted Text](literal-text.html)
 [Records and Tuples](records-tuples.html)
 [Operator Precedence](oper-prec.html)
 [References](references.html)
 [Reference Subsets](refsubsets.html)
 [Arithmetic Overflow](arith-overflow.html)
 [Error Management](errors.html)
 [Translate](translate.html)

Module documentation:

- [MText](MText.html) -- Text objects.
 [MArray](MArray.html) -- An array/list of values.
 [MURL](MURL.html) -- Create and read URL objects.  Used for identifying locations/resources in networking and file systems.
 [MFile](MFile.html) -- Read or create files.

Module documentation to be added:

- [MImage](MImage.html) -- Graphics.  Drawing onto an offscreen "canvas".
 [MIndexedArray](MIndexedArray.html) -- Array of items with attributes indexed for fast searching. Advanced associative array.
 [MChain](MChain.html) -- Link records together to form a traversable chain either flat or hierarchical (list or tree).  Link types (next/prev/parent/etc) are individually enabled.
 [MGUI](MGUI.html) -- Display a Graphical User Interface (GUI) by messaging a GUI process local or remote.
 [MWindow](MWindow.html) -- For displaying an image on the screen.  A low-level part of GUI implementation.
 [MCLI](MCLI.html) -- Command Line Interface.
 [MMessage](MMessage.html) -- Inter-process messaging system supporting both local and remote processes.
 [MFileSys](MFileSys.html) -- File System, files, folders, volumes, disks, etc.
 [MNetwork](MNetwork.html) -- TCP/IP networking, ethernet, etc.
 [MDatabase](MDatabase.html) -- Access to database engines, including SQL databases. sqlite. ODBC.
 [MExtFlatten](MExtFlatten.html) -- Extensible Flattening Format (XFF).
 [MEncrypt](MEncrypt.html) -- Interface to various encryption algorithms.  AES.
 [MMsgDigest](MMsgDigest.html) -- Interface to various message digest / hashing / checksum algorithms.  SHA. CRC. FNV.
 [MTime](MTime.html) -- Getting the current time/date, calculating elapsed time, etc.
 [MFracFloat](MFracFloat.html) -- Practically unlimited precision fractional floating-point numbers in any radix/base.  Useful for advanced maths and asymmetric cryptography.
 [MJournalFile](MJournalFile.html) -- Efficiently storing messages to a journal/log file.
 [MBinDataReader](MBinDataReader.html) -- Read a file (or data stream) in a binary data format.  Both big and little endian supported.
 [MBinDataMaker](MBinDataMaker.html) -- Make a file in a binary data format.  Both big and little endian supported.

Third-party libraries to be supported:

- [MZlib](MZlib.html) -- zlib compression library.
 [MPNG](MPNG.html) -- Interface to LibPNG library for making and decoding PNG images.
 [MJPEG](MJPEG.html) -- Interface to IJG library for making and decoding JPEG images. Or perhaps as a generic MImageDecoder module with plugins, or perhaps a part of MGfx.
 [MImageMagick](MImageMagick.html) -- Interface to ImageMagick image manipulation and conversion library.
 [MRegex](MRegex.html) -- Searching using Regular Expressions. PCRE library.
