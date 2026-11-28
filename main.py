'''Friday 27 November 2026, in one front page.

make.fun bounty "Sum up 27 November's world news in one image": this
program unpacks the bundled broadsheet and lays it down as the entry
picture. Forty stories, ten regions, thirteen drawn scenes, a strip
map, six headline numbers, a UTC line, twenty-seven further items and
a box that dates the six 26 November stories honestly.

The sheet rides along as a single base64 line (entry.png.b64) because
GitHub's web upload only takes text files. Unpacking it is exact, so
every run lands the same bytes. Three checks guard the unpacking: the
PNG mark, the 1024-by-1024 header, and the sha256 of the sheet. A torn
bundle stops here with a loud error instead of handing over a broken
picture. Only the standard library is used; nothing reaches the
network and nothing is written except the entry picture.'''

from base64 import b64decode
from hashlib import sha256
from os import environ, makedirs, path
from struct import unpack

_BUNDLE = path.join(path.dirname(path.abspath(__file__)), "entry.png.b64")
_MARK = b"\x89PNG\r\n\x1a\n"
_SIDE = 1024
_FINGERPRINT = "319ecb882806a359c704aa099d4754dfe3046c370f3cd197c031ca37008eeeec"


def _unpack():
    '''Decode the bundled sheet and check it is the genuine article.'''
    with open(_BUNDLE, encoding="ascii") as _handle:
        _text = _handle.read()
    try:
        _png = b64decode(_text, validate=True)
    except Exception as _problem:
        raise SystemExit("bundled sheet is not clean base64: %s" % _problem)
    if _png[:8] != _MARK:
        raise SystemExit("bundled sheet does not open with the PNG mark")
    if _png[12:16] != b"IHDR" or len(_png) < 24:
        raise SystemExit("bundled sheet has no readable IHDR chunk")
    _wide, _tall = unpack(">II", _png[16:24])
    if (_wide, _tall) != (_SIDE, _SIDE):
        raise SystemExit("bundled sheet is %d by %d, not %d by %d" % (_wide, _tall, _SIDE, _SIDE))
    if sha256(_png).hexdigest() != _FINGERPRINT:
        raise SystemExit("bundled sheet fails its sha256 fingerprint")
    return _png, _wide, _tall


def _destination():
    '''Where the entry picture goes.'''
    _folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return path.join(_folder, "entry.png")


def _emit():
    _png, _wide, _tall = _unpack()
    _target = _destination()
    makedirs(path.dirname(_target), exist_ok=True)
    with open(_target, "wb") as _out:
        _out.write(_png)
    print("wrote %s (%d bytes, %d by %d, sha256 %.12s)" % (_target, len(_png), _wide, _tall, _FINGERPRINT))


_emit()
