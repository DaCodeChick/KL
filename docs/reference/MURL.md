---
source_file: MURL.html
original_url: http://www.haxial.com:80/products/compiler/docs/MURL.html
wayback_capture_url: https://web.archive.org/web/20080605083911/http://www.haxial.com:80/products/compiler/docs/MURL.html
wayback_capture_timestamp: 20080605083911
note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/.
---

*The Haxial Programming Language*

# MURL Module

## Contents

[**Set** *inDstURL, inSrcURL*](MURL.md#Set)
[**SetScheme** *inURL, inScheme*](MURL.md#SetScheme)
[**GetScheme** *inURL, dstScheme*](MURL.md#GetScheme)
[**SetHostName** *inURL, inName*](MURL.md#SetHostName)
[**GetHostName** *inURL, dstName*](MURL.md#GetHostName)
[**SetHostAddress** *inURL, inAddress*](MURL.md#SetHostAddress)
[**GetHostAddress** *inURL, dstAddress*](MURL.md#GetHostAddress)
[**SetPortNumber** *inURL, inPort*](MURL.md#SetPortNumber)
[**GetPortNumber** *inURL, dstPort*](MURL.md#GetPortNumber)
[**SetPortNumberAsInt** *inURL, inPort*](MURL.md#SetPortNumberAsInt)
[**GetPortNumberAsInt** *inURL, outPort*](MURL.md#GetPortNumberAsInt)
[**SetNIC** *inURL, inNIC*](MURL.md#SetNIC)
[**GetNIC** *inURL, dstNIC*](MURL.md#GetNIC)
[**SetUserName** *inURL, inName*](MURL.md#SetUserName)
[**GetUserName** *inURL, dstName*](MURL.md#GetUserName)
[**SetPassword** *inURL, inPassword*](MURL.md#SetPassword)
[**GetPassword** *inURL, dstPassword*](MURL.md#GetPassword)
[**SetSectionName** *inURL, inSection*](MURL.md#SetSectionName)
[**GetSectionName** *inURL, dstSection*](MURL.md#GetSectionName)
[**SetFileType** *inURL, inFileType*](MURL.md#SetFileType)
[**GetFileType** *inURL, dstFileType*](MURL.md#GetFileType)

[**SetPathStart** *inURL, inStart*](MURL.md#SetPathStart)
[**GetPathStart** *inURL, outStart*](MURL.md#GetPathStart)
[**SetPathName** *inURL, inOrdinal, inName, inType*](MURL.md#SetPathName)
[**GetPathName** *inURL, inOrdinal, dstName, outType*](MURL.md#GetPathName)
[**GetPathTarget** *inURL, dstName, outType*](MURL.md#GetPathTarget)
[**AppendPathName** *inURL, inName, inType*](MURL.md#AppendPathName)
[**InsertPathName** *inURL, inOrdinal, inName, inType*](MURL.md#InsertPathName)
[**RemovePathName** *inURL, inOrdinal*](MURL.md#RemovePathName)
[**GetPathCount** *inURL, outCount*](MURL.md#GetPathCount)

[**AddOrReplaceQuery** *inURL, inKey, inValue*](MURL.md#AddOrReplaceQuery)
[**RemoveQuery** *inURL, inKey, outFound*](MURL.md#RemoveQuery)
[**GetQuery** *inURL, inKey, dstValue*](MURL.md#GetQuery)
[**GetQueryByOrdinal** *inURL, inOrdinal, dstKey, dstValue*](MURL.md#GetQueryByOrdinal)
[**GetQueryCount** *inURL, outCount*](MURL.md#GetQueryCount)

[**AppendURL** *inDstURL, inSrcURL, inOptions*](MURL.md#AppendURL)
[**ToText** *inURL, dstText, inOptions*](MURL.md#ToText)
[**FromText** *inURL, srcText, inOptions*](MURL.md#FromText)

[\[Documentation main page\]](Haxial Compiler Documentation.md)
