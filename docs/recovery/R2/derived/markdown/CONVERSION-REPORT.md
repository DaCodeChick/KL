# Conversion Report

Sources: 24 files (HTML documents and KL example).
Converted this run: 24; skipped (unchanged): 0.

## Methodology

Python 3 standard library only, fully offline. The Wayback
toolbar insert (between the BEGIN/END WAYBACK TOOLBAR INSERT
markers) and the document head are removed before conversion;
only historical body content is converted. Provenance
(original URL, capture URL, timestamp) is extracted from the
Wayback `__wm.wombat` call before cleanup. Hyperlinks are
unwrapped from Wayback playback URLs; local Markdown links are
written only for targets unambiguously present in the corpus.
Tables with spans or irregular row lengths are preserved as
embedded HTML. `ExampleProgram.kl` is copied byte-for-byte.

## Validation

- Source and generated SHA-256 hashes recorded in
  `SOURCE-SHA256.txt` / `MARKDOWN-SHA256.txt`.
- Incremental validity uses source hash, generated hash,
  utility hash, and configuration version.
- Run `convert_ref.py --verify` for a write-free check.

## Unresolved historical links

190 hyperlink(s) resolve to destinations absent
from the local corpus (preserved as historical destinations;
see `LINK-MAP.json`).

## Conversion warnings

- `R2-compiler-attrib-types-20080605083935.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-compiler-attrib-types-20080605083935.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/template/cd-header.jpg (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/template/download-title.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/template/diag-stripe730.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/listicons/blank.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20080604082525.html`: Missing local asset referenced: /web/20080604082525im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/template/cd-header.jpg (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/template/download-title.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/template/diag-stripe730.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/blank.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-compiler-download-20081011231332.html`: Missing local asset referenced: /web/20081011231332im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-compiler-expressions-20080605083715.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-compiler-expressions-20080605083715.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-compiler-landing-20081011045229.html`: Missing local asset referenced: /web/20081011045229im_/http://www.haxial.com/logo-shadowy-sml.gif (preserved as historical reference)
- `R2-compiler-literal-text-20080605084007.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-compiler-literal-text-20080605084007.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-haxial-home-cessation-20090803062008.html`: Missing local asset referenced: /web/20090803062008im_/http://www.haxial.com/email_addr.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/template/cd-header.jpg (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/template/download-title.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/template/diag-stripe730.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/blank.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-20080725184710.html`: Missing local asset referenced: /web/20080725184710im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/template/cd-header.jpg (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/template/download-title.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/template/diag-stripe730.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/blank.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/diricon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-download-old-20081121054419.html`: Missing local asset referenced: /web/20081121054419im_/http://www.haxial.com/listicons/fileicon.gif (preserved as historical reference)
- `R2-kre-expressions-20080907193003.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-kre-expressions-20080907193003.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-kre-landing-20071115181625.html`: Missing local asset referenced: /web/20071216052145im_/http://www.haxial.com/logo-shadowy-sml.gif (preserved as historical reference)
- `R2-kre-references-20081121055343.html`: Complex table preserved as embedded HTML (row/column spans or irregular row lengths)
- `R2-secondary-technowiki-history.html`: Missing local asset referenced: /logo.png (preserved as historical reference)
- `R2-secondary-technowiki-history.html`: Missing local asset referenced: /facebook.gif (preserved as historical reference)

## Known limitations

- Missing historical assets are preserved as references only.
- Markdown is a derived representation; the original HTML is
  authoritative for table structure and warning placement.
